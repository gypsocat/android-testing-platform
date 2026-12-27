from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, Header, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from .db import get_connection, utc_now


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOFTWARE_TEST_ROOT = PROJECT_ROOT / "reports" / "software-tests"
MAX_EXE_SIZE = 200 * 1024 * 1024
LEASE_SECONDS = 120

router = APIRouter(prefix="/api", tags=["software-tests"])


class WorkerIdentity(BaseModel):
    worker_id: str = Field(min_length=1, max_length=128)


class WorkerEvent(BaseModel):
    event_type: Literal["log", "state", "action"]
    message: str | None = Field(default=None, max_length=4000)
    payload: dict[str, Any] = Field(default_factory=dict)


class WorkerCompletion(BaseModel):
    status: Literal["completed", "failed"]
    result: dict[str, Any] = Field(default_factory=dict)
    error_message: str | None = Field(default=None, max_length=4000)


def init_software_test_db() -> None:
    with get_connection() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS software_test_jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                exe_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                max_actions INTEGER NOT NULL,
                timeout_seconds INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'queued',
                worker_id TEXT,
                lease_expires_at TEXT,
                result_json TEXT,
                analysis_json TEXT,
                ai_analysis_json TEXT,
                analysis_status TEXT NOT NULL DEFAULT 'pending',
                analysis_error TEXT,
                error_message TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                started_at TEXT,
                completed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS software_test_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                message TEXT,
                payload_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                FOREIGN KEY(task_id) REFERENCES software_test_jobs(id)
            );
            CREATE INDEX IF NOT EXISTS idx_software_test_jobs_status
            ON software_test_jobs(status, created_at);
            CREATE INDEX IF NOT EXISTS idx_software_test_events_task
            ON software_test_events(task_id, id);
            CREATE TABLE IF NOT EXISTS software_test_state_transitions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                source_state_hash TEXT NOT NULL,
                target_state_hash TEXT NOT NULL,
                action_json TEXT NOT NULL,
                observed_count INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(task_id, source_state_hash, target_state_hash, action_json),
                FOREIGN KEY(task_id) REFERENCES software_test_jobs(id)
            );
            CREATE INDEX IF NOT EXISTS idx_software_state_transitions_task
            ON software_test_state_transitions(task_id, id);
            """
        )
        columns = {row["name"] for row in connection.execute("PRAGMA table_info(software_test_jobs)").fetchall()}
        if "analysis_json" not in columns:
            connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_json TEXT")
        if "ai_analysis_json" not in columns:
            connection.execute("ALTER TABLE software_test_jobs ADD COLUMN ai_analysis_json TEXT")
        if "analysis_status" not in columns:
            connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_status TEXT NOT NULL DEFAULT 'pending'")
        if "analysis_error" not in columns:
            connection.execute("ALTER TABLE software_test_jobs ADD COLUMN analysis_error TEXT")


def require_worker_token(x_worker_token: str | None = Header(default=None)) -> None:
    expected = os.getenv("SOFTWARE_WORKER_TOKEN")
    if expected and x_worker_token != expected:
        raise HTTPException(status_code=401, detail="Invalid worker token")


def _task_dir(task_id: int) -> Path:
    return SOFTWARE_TEST_ROOT / str(task_id)


def _delete_task_dir(task_id: int) -> None:
    task_dir = _task_dir(task_id).resolve()
    root = SOFTWARE_TEST_ROOT.resolve()
    if task_dir.parent == root and task_dir.is_dir():
        shutil.rmtree(task_dir)


def _load_json(value: str | None, default: Any = None) -> Any:
    try:
        return json.loads(value) if value else default
    except (TypeError, json.JSONDecodeError):
        return default


def _serialize(row: sqlite3.Row | None, include_events: bool = False) -> dict[str, Any] | None:
    if row is None:
        return None
    task = dict(row)
    task.pop("exe_path", None)
    task["task_id"] = task["id"]
    task["result"] = _load_json(task.pop("result_json"), None)
    task["analysis"] = _load_json(task.pop("analysis_json"), None)
    task["ai_analysis"] = _load_json(task.pop("ai_analysis_json"), None)
    task["download_url"] = f"/api/software-worker/tasks/{task['id']}/exe"
    task["artifact_base_url"] = f"/api/software-tests/{task['id']}/artifacts/"
    if include_events:
        with get_connection() as connection:
            events = connection.execute(
                "SELECT id, event_type, message, payload_json, created_at FROM software_test_events WHERE task_id = ? ORDER BY id",
                (task["id"],),
            ).fetchall()
        task["events"] = [
            {**dict(event), "payload": _load_json(event["payload_json"], {})}
            for event in events
        ]
        for event in task["events"]:
            event.pop("payload_json", None)
        transition_rows = connection.execute(
            "SELECT * FROM software_test_state_transitions WHERE task_id=? ORDER BY observed_count DESC, id",
            (task["id"],),
        ).fetchall()
        task["state_transitions"] = [
            {**dict(transition), "action": _load_json(transition["action_json"], {})}
            for transition in transition_rows
        ]
        for transition in task["state_transitions"]:
            transition.pop("action_json", None)
    return task


def _get_job(task_id: int) -> sqlite3.Row | None:
    with get_connection() as connection:
        return connection.execute("SELECT * FROM software_test_jobs WHERE id = ?", (task_id,)).fetchone()


def _has_active_lease(task: sqlite3.Row) -> bool:
    if task["status"] not in {"claimed", "running"}:
        return False
    lease = task["lease_expires_at"]
    return bool(lease and datetime.fromisoformat(lease) >= datetime.now(timezone.utc))


def _run_static_analysis(task_id: int, exe_path: str) -> None:
    from tester.software.software_engine import SoftwareSecurityEngine

    with get_connection() as connection:
        connection.execute(
            "UPDATE software_test_jobs SET analysis_status = 'running', updated_at = ? WHERE id = ?",
            (utc_now(), task_id),
        )
    try:
        analysis_dir = _task_dir(task_id) / "analysis"
        result = SoftwareSecurityEngine(exe_path, analysis_dir).run()
        from ai.analyzer import analyze_errors
        findings = result.get("findings", []) if isinstance(result, dict) else []
        errors = [
            {"index": index, "type": finding.get("category", "security"), "message": finding.get("description", ""), "target": finding.get("title", "")}
            for index, finding in enumerate(findings, start=1)
        ]
        ai_analysis = analyze_errors(Path(exe_path).name, errors, [])
        with get_connection() as connection:
            connection.execute(
                "UPDATE software_test_jobs SET analysis_status = 'completed', analysis_json = ?, ai_analysis_json = ?, analysis_error = NULL, updated_at = ? WHERE id = ?",
                (json.dumps(result, ensure_ascii=False), json.dumps(ai_analysis, ensure_ascii=False), utc_now(), task_id),
            )
    except Exception as error:
        with get_connection() as connection:
            connection.execute(
                "UPDATE software_test_jobs SET analysis_status = 'failed', analysis_error = ?, updated_at = ? WHERE id = ?",
                (str(error)[:4000], utc_now(), task_id),
            )
    except Exception as exc:
        with get_connection() as connection:
            connection.execute(
                "UPDATE software_test_jobs SET analysis_status = 'failed', analysis_error = ?, updated_at = ? WHERE id = ?",
                (str(exc)[:4000], utc_now(), task_id),
            )


def _owned_job(task_id: int, worker_id: str) -> sqlite3.Row:
    row = _get_job(task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Software test not found")
    if row["worker_id"] != worker_id or row["status"] not in {"claimed", "running"}:
        raise HTTPException(status_code=409, detail="Task is not owned by this worker")
    lease_expires_at = row["lease_expires_at"]
    if lease_expires_at and datetime.fromisoformat(lease_expires_at) < datetime.now(timezone.utc):
        raise HTTPException(status_code=409, detail="Task lease has expired")
    return row


@router.post("/software-tests", status_code=status.HTTP_201_CREATED)
async def create_software_test(
    background_tasks: BackgroundTasks,
    exe: UploadFile = File(...),
    max_actions: int = Form(default=50, ge=1, le=1000),
    timeout_seconds: int = Form(default=300, ge=10, le=7200),
) -> dict[str, Any]:
    filename = Path(exe.filename or "").name
    if Path(filename).suffix.lower() != ".exe":
        raise HTTPException(status_code=400, detail="Only Windows .exe files are supported")
    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO software_test_jobs
            (filename, exe_path, sha256, file_size, max_actions, timeout_seconds, status, created_at, updated_at)
            VALUES (?, '', '', 0, ?, ?, 'queued', ?, ?)""",
            (filename, max_actions, timeout_seconds, timestamp, timestamp),
        )
        task_id = int(cursor.lastrowid)
    task_dir = _task_dir(task_id)
    task_dir.mkdir(parents=True, exist_ok=True)
    target = task_dir / filename
    digest = hashlib.sha256()
    file_size = 0
    try:
        with target.open("wb") as output:
            while chunk := await exe.read(1024 * 1024):
                file_size += len(chunk)
                if file_size > MAX_EXE_SIZE:
                    raise HTTPException(status_code=413, detail="EXE cannot exceed 200 MB")
                digest.update(chunk)
                output.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        with get_connection() as connection:
            connection.execute("DELETE FROM software_test_jobs WHERE id = ?", (task_id,))
        raise
    with get_connection() as connection:
        connection.execute(
            "UPDATE software_test_jobs SET exe_path = ?, sha256 = ?, file_size = ?, updated_at = ? WHERE id = ?",
            (str(target), digest.hexdigest(), file_size, utc_now(), task_id),
        )
    background_tasks.add_task(_run_static_analysis, task_id, str(target))
    return _serialize(_get_job(task_id)) or {}


@router.get("/software-tests/{task_id}")
def get_software_test(task_id: int) -> dict[str, Any]:
    task = _serialize(_get_job(task_id), include_events=True)
    if task is None:
        raise HTTPException(status_code=404, detail="Software test not found")
    return task


@router.get("/software-tests")
def list_software_tests(limit: int = 20) -> list[dict[str, Any]]:
    limit = max(1, min(limit, 100))
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM software_test_jobs ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [_serialize(row) or {} for row in rows]


@router.delete("/software-tests/{task_id}")
def delete_software_test(task_id: int) -> None:
    task = _get_job(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Software test not found")
    if _has_active_lease(task):
        raise HTTPException(status_code=409, detail="Wait for the active software test to finish before deleting it")
    with get_connection() as connection:
        connection.execute("DELETE FROM software_test_events WHERE task_id=?", (task_id,))
        connection.execute("DELETE FROM software_test_state_transitions WHERE task_id=?", (task_id,))
        connection.execute("DELETE FROM software_test_jobs WHERE id=?", (task_id,))
    _delete_task_dir(task_id)


@router.get("/software-tests/{task_id}/artifacts/{artifact_name:path}")
def get_software_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
    if _get_job(task_id) is None:
        raise HTTPException(status_code=404, detail="Software test not found")
    artifact_root = (_task_dir(task_id) / "artifacts").resolve()
    requested = (artifact_root / artifact_name).resolve()
    if artifact_root not in requested.parents or not requested.is_file():
        raise HTTPException(status_code=404, detail="Artifact not found")
    return FileResponse(requested)


@router.post("/software-worker/tasks/claim", dependencies=[Depends(require_worker_token)])
def claim_software_test(identity: WorkerIdentity) -> dict[str, Any] | None:
    now = datetime.now(timezone.utc)
    lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
    with get_connection() as connection:
        connection.execute("BEGIN IMMEDIATE")
        row = connection.execute(
            """SELECT * FROM software_test_jobs
            WHERE status = 'queued' OR (status IN ('claimed', 'running') AND lease_expires_at < ?)
            ORDER BY created_at LIMIT 1""",
            (now.isoformat(),),
        ).fetchone()
        if row is None:
            return None
        connection.execute(
            """UPDATE software_test_jobs SET status = 'claimed', worker_id = ?, lease_expires_at = ?,
            started_at = COALESCE(started_at, ?), updated_at = ? WHERE id = ?""",
            (identity.worker_id, lease, now.isoformat(), now.isoformat(), row["id"]),
        )
        claimed = connection.execute("SELECT * FROM software_test_jobs WHERE id = ?", (row["id"],)).fetchone()
    return _serialize(claimed)


@router.get("/software-worker/tasks/{task_id}/exe", dependencies=[Depends(require_worker_token)])
def download_software_test_exe(task_id: int, worker_id: str) -> FileResponse:
    row = _owned_job(task_id, worker_id)
    path = Path(row["exe_path"])
    if not path.is_file():
        raise HTTPException(status_code=404, detail="EXE not found")
    return FileResponse(path, filename=row["filename"], media_type="application/vnd.microsoft.portable-executable")


@router.post("/software-worker/tasks/{task_id}/heartbeat", dependencies=[Depends(require_worker_token)])
def heartbeat_software_test(task_id: int, identity: WorkerIdentity) -> dict[str, Any]:
    _owned_job(task_id, identity.worker_id)
    now = datetime.now(timezone.utc)
    lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
    with get_connection() as connection:
        connection.execute(
            "UPDATE software_test_jobs SET status = 'running', lease_expires_at = ?, updated_at = ? WHERE id = ?",
            (lease, now.isoformat(), task_id),
        )
    return {"task_id": task_id, "status": "running", "lease_expires_at": lease}


@router.post("/software-worker/tasks/{task_id}/events", dependencies=[Depends(require_worker_token)])
def add_software_test_event(task_id: int, worker_id: str, event: WorkerEvent) -> dict[str, int]:
    _owned_job(task_id, worker_id)
    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO software_test_events (task_id, event_type, message, payload_json, created_at) VALUES (?, ?, ?, ?, ?)",
            (task_id, event.event_type, event.message, json.dumps(event.payload, ensure_ascii=False), timestamp),
        )
        source = event.payload.get("before_state_hash")
        target = event.payload.get("after_state_hash")
        action_type = event.payload.get("action_type")
        if event.event_type == "action" and isinstance(source, str) and isinstance(target, str) and isinstance(action_type, str):
            action = {"kind": action_type, "target": event.payload.get("control_identifier", "")}
            action_json = json.dumps(action, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            connection.execute(
                """INSERT INTO software_test_state_transitions
                (task_id, source_state_hash, target_state_hash, action_json, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(task_id, source_state_hash, target_state_hash, action_json)
                DO UPDATE SET observed_count=observed_count+1, updated_at=excluded.updated_at""",
                (task_id, source, target, action_json, timestamp, timestamp),
            )
    return {"event_id": int(cursor.lastrowid)}


@router.post("/software-worker/tasks/{task_id}/artifacts", dependencies=[Depends(require_worker_token)])
async def upload_software_test_artifact(
    task_id: int,
    worker_id: str = Form(...),
    artifact: UploadFile = File(...),
) -> dict[str, str]:
    _owned_job(task_id, worker_id)
    filename = Path(artifact.filename or "artifact.bin").name
    artifact_dir = _task_dir(task_id) / "artifacts"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    target = artifact_dir / filename
    with target.open("wb") as output:
        while chunk := await artifact.read(1024 * 1024):
            output.write(chunk)
    return {"name": filename, "url": f"/api/software-tests/{task_id}/artifacts/{filename}"}


@router.post("/software-worker/tasks/{task_id}/complete", dependencies=[Depends(require_worker_token)])
def complete_software_test(task_id: int, worker_id: str, completion: WorkerCompletion) -> dict[str, Any]:
    _owned_job(task_id, worker_id)
    now = utc_now()
    with get_connection() as connection:
        connection.execute(
            """UPDATE software_test_jobs SET status = ?, result_json = ?, error_message = ?,
            lease_expires_at = NULL, completed_at = ?, updated_at = ? WHERE id = ?""",
            (completion.status, json.dumps(completion.result, ensure_ascii=False), completion.error_message, now, now, task_id),
        )
    return _serialize(_get_job(task_id)) or {}
