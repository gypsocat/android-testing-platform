from __future__ import annotations

import hashlib
import json
import os
import shutil
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Literal

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from .db import get_connection, utc_now
from .android_reports import render_android_report
from tester.android.algorithms import load_algorithms


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ANDROID_TEST_ROOT = PROJECT_ROOT / "reports" / "android-tests"
MAX_APK_SIZE = 500 * 1024 * 1024
LEASE_SECONDS = 120

router = APIRouter(prefix="/api", tags=["android-tests"])


class AndroidWorkerIdentity(BaseModel):
    worker_id: str = Field(min_length=1, max_length=128)
    device_id: str | None = Field(default=None, max_length=256)


class AndroidWorkerEvent(BaseModel):
    event_type: Literal["log", "state", "action", "error"]
    message: str | None = Field(default=None, max_length=4000)
    payload: dict[str, Any] = Field(default_factory=dict)


class AndroidWorkerCompletion(BaseModel):
    status: Literal["completed", "failed", "cancelled"]
    result: dict[str, Any] = Field(default_factory=dict)
    error_message: str | None = Field(default=None, max_length=4000)


class AndroidFalsePositive(BaseModel):
    fingerprint: str = Field(min_length=8, max_length=128)
    error_type: str = Field(min_length=1, max_length=64)
    note: str | None = Field(default=None, max_length=1000)


def init_android_test_db() -> None:
    with get_connection() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS android_test_jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                apk_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                device_id TEXT,
                test_cases INTEGER NOT NULL DEFAULT 3,
                events_per_case INTEGER NOT NULL DEFAULT 50,
                algorithm TEXT NOT NULL DEFAULT 'random',
                seed INTEGER,
                property_probability REAL NOT NULL DEFAULT 0.2,
                enable_properties INTEGER NOT NULL DEFAULT 0,
                action_weights_json TEXT NOT NULL DEFAULT '{}',
                replay_of_task_id INTEGER,
                replay_actions_json TEXT,
                swipe_directions_json TEXT NOT NULL DEFAULT '["up"]',
                cancel_requested INTEGER NOT NULL DEFAULT 0,
                pause_requested INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'queued',
                worker_id TEXT,
                lease_expires_at TEXT,
                result_json TEXT,
                ai_analysis_json TEXT,
                error_message TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                started_at TEXT,
                completed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS android_test_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                message TEXT,
                payload_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                FOREIGN KEY(task_id) REFERENCES android_test_jobs(id)
            );
            CREATE INDEX IF NOT EXISTS idx_android_test_jobs_status
            ON android_test_jobs(status, created_at);
            CREATE INDEX IF NOT EXISTS idx_android_test_events_task
            ON android_test_events(task_id, id);
            CREATE TABLE IF NOT EXISTS android_test_state_transitions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                source_state_hash TEXT NOT NULL,
                target_state_hash TEXT NOT NULL,
                action_json TEXT NOT NULL,
                observed_count INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(task_id, source_state_hash, target_state_hash, action_json),
                FOREIGN KEY(task_id) REFERENCES android_test_jobs(id)
            );
            CREATE INDEX IF NOT EXISTS idx_android_state_transitions_task
            ON android_test_state_transitions(task_id, id);
            CREATE TABLE IF NOT EXISTS android_false_positive_rules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                fingerprint TEXT NOT NULL,
                error_type TEXT NOT NULL,
                apk_sha256 TEXT,
                note TEXT,
                created_at TEXT NOT NULL,
                UNIQUE(task_id, fingerprint, error_type),
                FOREIGN KEY(task_id) REFERENCES android_test_jobs(id)
            );
            """
        )
        columns = {row["name"] for row in connection.execute("PRAGMA table_info(android_test_jobs)")}
        if "replay_of_task_id" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN replay_of_task_id INTEGER")
        if "replay_actions_json" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN replay_actions_json TEXT")
        if "cancel_requested" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN cancel_requested INTEGER NOT NULL DEFAULT 0")
        if "pause_requested" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN pause_requested INTEGER NOT NULL DEFAULT 0")
        if "swipe_directions_json" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN swipe_directions_json TEXT NOT NULL DEFAULT '[""up""]'")
        if "ai_analysis_json" not in columns:
            connection.execute("ALTER TABLE android_test_jobs ADD COLUMN ai_analysis_json TEXT")
        false_positive_columns = {row["name"] for row in connection.execute("PRAGMA table_info(android_false_positive_rules)")}
        if "apk_sha256" not in false_positive_columns:
            connection.execute("ALTER TABLE android_false_positive_rules ADD COLUMN apk_sha256 TEXT")
        connection.execute("CREATE INDEX IF NOT EXISTS idx_android_false_positive_sha ON android_false_positive_rules(apk_sha256, fingerprint, error_type)")


def require_android_worker_token(x_worker_token: str | None = Header(default=None)) -> None:
    expected = os.getenv("ANDROID_WORKER_TOKEN") or os.getenv("SOFTWARE_WORKER_TOKEN")
    if expected and x_worker_token != expected:
        raise HTTPException(status_code=401, detail="Invalid Android worker token")


def _task_dir(task_id: int) -> Path:
    return ANDROID_TEST_ROOT / str(task_id)


def _delete_task_dir(task_id: int) -> None:
    task_dir = _task_dir(task_id).resolve()
    root = ANDROID_TEST_ROOT.resolve()
    if task_dir.parent == root and task_dir.is_dir():
        shutil.rmtree(task_dir)


def _has_active_lease(task: sqlite3.Row) -> bool:
    if task["status"] not in {"claimed", "running", "paused"}:
        return False
    lease = task["lease_expires_at"]
    return bool(lease and datetime.fromisoformat(lease) >= datetime.now(timezone.utc))


def _load_json(value: str | None, default: str) -> Any:
    try:
        return json.loads(value or default)
    except (TypeError, json.JSONDecodeError):
        return json.loads(default)


def _serialize(row: sqlite3.Row | None, include_events: bool = False) -> dict[str, Any] | None:
    if row is None:
        return None
    task = dict(row)
    task.pop("apk_path", None)
    task["task_id"] = task["id"]
    task["enable_properties"] = bool(task["enable_properties"])
    task["cancel_requested"] = bool(task["cancel_requested"])
    task["pause_requested"] = bool(task["pause_requested"])
    task["action_weights"] = _load_json(task.pop("action_weights_json"), "{}")
    task["swipe_directions"] = _load_json(task.pop("swipe_directions_json"), "[\"up\"]")
    task["replay_actions"] = _load_json(task.pop("replay_actions_json"), "null")
    task["result"] = _load_json(task.pop("result_json"), "null")
    task["ai_analysis"] = _load_json(task.pop("ai_analysis_json"), "null")
    task["download_url"] = f"/api/android-worker/tasks/{task['id']}/apk"
    task["artifact_base_url"] = f"/api/android-tests/{task['id']}/artifacts/"
    report_path = _task_dir(task["id"]) / "artifacts" / "report.html"
    task["report_url"] = f"/api/android-tests/{task['id']}/artifacts/report.html" if report_path.is_file() else None
    if include_events:
        with get_connection() as connection:
            rows = connection.execute(
                "SELECT * FROM android_test_events WHERE task_id = ? ORDER BY id", (task["id"],)
            ).fetchall()
        task["events"] = [
            {**dict(event), "payload": json.loads(event["payload_json"] or "{}")} for event in rows
        ]
        transition_rows = connection.execute(
            "SELECT * FROM android_test_state_transitions WHERE task_id=? ORDER BY observed_count DESC, id",
            (task["id"],),
        ).fetchall()
        task["state_transitions"] = [
            {**dict(transition), "action": json.loads(transition["action_json"])}
            for transition in transition_rows
        ]
        for transition in task["state_transitions"]:
            transition.pop("action_json", None)
        fingerprints = {
            (row["fingerprint"], row["error_type"])
            for row in connection.execute(
                "SELECT fingerprint, error_type FROM android_false_positive_rules WHERE task_id=? OR apk_sha256=?",
                (task["id"], task["sha256"]),
            )
        }
        for event in task["events"]:
            event.pop("payload_json", None)
            payload = event["payload"]
            if event["event_type"] == "error" and isinstance(payload.get("fingerprint"), str):
                payload["suppressed"] = (payload["fingerprint"], str(payload.get("type", "error"))) in fingerprints
    return task


def _get_job(task_id: int) -> sqlite3.Row | None:
    with get_connection() as connection:
        return connection.execute("SELECT * FROM android_test_jobs WHERE id = ?", (task_id,)).fetchone()


def _owned_job(task_id: int, worker_id: str) -> sqlite3.Row:
    row = _get_job(task_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    if row["worker_id"] != worker_id or row["status"] not in {"claimed", "running", "paused"}:
        raise HTTPException(status_code=409, detail="Task is not owned by this worker")
    lease = row["lease_expires_at"]
    if lease and datetime.fromisoformat(lease) < datetime.now(timezone.utc):
        raise HTTPException(status_code=409, detail="Task lease has expired")
    return row


@router.post("/android-tests", status_code=status.HTTP_201_CREATED)
async def create_android_test(
    apk: UploadFile = File(...),
    device_id: str = Form(..., min_length=1, max_length=256),
    test_cases: int = Form(default=3, ge=1, le=100),
    events_per_case: int = Form(default=50, ge=1, le=2000),
    algorithm: str = Form(default="random", pattern="^[A-Za-z0-9_.-]+$"),
    seed: int | None = Form(default=None),
    property_probability: float = Form(default=0.2, ge=0, le=1),
    enable_properties: bool = Form(default=False),
    action_weights: str = Form(default='{"click":0.7,"long_click":0.0,"swipe":0.0,"input":0.15,"back":0.05}'),
    swipe_directions: str = Form(default='["up"]'),
) -> dict[str, Any]:
    filename = Path(apk.filename or "").name
    if Path(filename).suffix.lower() != ".apk":
        raise HTTPException(status_code=400, detail="Only Android .apk files are supported")
    if algorithm not in load_algorithms():
        raise HTTPException(status_code=400, detail=f"Unsupported Android exploration algorithm: {algorithm}")
    try:
        parsed_weights = json.loads(action_weights)
        if not isinstance(parsed_weights, dict):
            raise ValueError
        allowed_actions = {"click", "long_click", "swipe", "input", "back"}
        if not parsed_weights or any(
            key not in allowed_actions or not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0
            for key, value in parsed_weights.items()
        ) or not any(value > 0 for value in parsed_weights.values()):
            raise ValueError
    except (TypeError, ValueError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail="action_weights must contain supported non-negative numeric weights with at least one positive value") from exc
    try:
        parsed_directions = json.loads(swipe_directions)
        if not isinstance(parsed_directions, list) or not parsed_directions or any(
            direction not in {"up", "down", "left", "right"} for direction in parsed_directions
        ):
            raise ValueError
    except (TypeError, ValueError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail="swipe_directions must be a non-empty JSON array of up, down, left, or right") from exc

    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO android_test_jobs
            (filename, apk_path, sha256, file_size, device_id, test_cases, events_per_case,
             algorithm, seed, property_probability, enable_properties, action_weights_json,
             swipe_directions_json, status, created_at, updated_at)
            VALUES (?, '', '', 0, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'uploading', ?, ?)""",
            (filename, device_id.strip(), test_cases, events_per_case, algorithm, seed,
             property_probability, int(enable_properties), json.dumps(parsed_weights), json.dumps(parsed_directions), timestamp, timestamp),
        )
        task_id = int(cursor.lastrowid)

    task_dir = _task_dir(task_id)
    task_dir.mkdir(parents=True, exist_ok=True)
    target = task_dir / filename
    digest = hashlib.sha256()
    file_size = 0
    try:
        with target.open("wb") as output:
            while chunk := await apk.read(1024 * 1024):
                file_size += len(chunk)
                if file_size > MAX_APK_SIZE:
                    raise HTTPException(status_code=413, detail="APK cannot exceed 500 MB")
                digest.update(chunk)
                output.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        with get_connection() as connection:
            connection.execute("DELETE FROM android_test_jobs WHERE id = ?", (task_id,))
        raise
    with get_connection() as connection:
        connection.execute(
            "UPDATE android_test_jobs SET apk_path = ?, sha256 = ?, file_size = ?, status = 'queued', updated_at = ? WHERE id = ?",
            (str(target), digest.hexdigest(), file_size, utc_now(), task_id),
        )
    return _serialize(_get_job(task_id)) or {}


@router.get("/android-tests/algorithms")
def list_android_algorithms() -> list[str]:
    return sorted(load_algorithms())


@router.get("/android-tests/{task_id}")
def get_android_test(task_id: int) -> dict[str, Any]:
    task = _serialize(_get_job(task_id), include_events=True)
    if task is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    return task


@router.post("/android-tests/{task_id}/replay", status_code=status.HTTP_201_CREATED)
def replay_android_test(task_id: int) -> dict[str, Any]:
    source = _get_job(task_id)
    if source is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    source_path = Path(source["apk_path"])
    if not source_path.is_file():
        raise HTTPException(status_code=404, detail="Source APK not found")
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT payload_json FROM android_test_events WHERE task_id=? AND event_type='action' ORDER BY id",
            (task_id,),
        ).fetchall()
    actions = []
    for row in rows:
        payload = json.loads(row["payload_json"] or "{}")
        if isinstance(payload.get("action"), dict):
            actions.append(payload["action"])
    if not actions:
        raise HTTPException(status_code=400, detail="The source task has no recorded actions to replay")

    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO android_test_jobs
            (filename, apk_path, sha256, file_size, device_id, test_cases, events_per_case,
             algorithm, seed, property_probability, enable_properties, action_weights_json,
             swipe_directions_json, replay_of_task_id, replay_actions_json, created_at, updated_at)
            VALUES (?, '', ?, ?, ?, 1, ?, 'replay', ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                source["filename"], source["sha256"], source["file_size"], source["device_id"],
                len(actions), source["seed"], source["property_probability"],
                source["enable_properties"], source["action_weights_json"], source["swipe_directions_json"],
                task_id, json.dumps(actions, ensure_ascii=False), timestamp, timestamp,
            ),
        )
        replay_task_id = int(cursor.lastrowid)
    replay_dir = _task_dir(replay_task_id)
    replay_dir.mkdir(parents=True, exist_ok=True)
    target = replay_dir / source["filename"]
    try:
        shutil.copyfile(source_path, target)
    except Exception:
        target.unlink(missing_ok=True)
        with get_connection() as connection:
            connection.execute("DELETE FROM android_test_jobs WHERE id=?", (replay_task_id,))
        raise
    with get_connection() as connection:
        connection.execute(
            "UPDATE android_test_jobs SET apk_path=?, updated_at=? WHERE id=?",
            (str(target), utc_now(), replay_task_id),
        )
    return _serialize(_get_job(replay_task_id)) or {}


@router.post("/android-tests/{task_id}/cancel")
def cancel_android_test(task_id: int) -> dict[str, Any]:
    task = _get_job(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    if task["status"] in {"completed", "failed", "cancelled"}:
        raise HTTPException(status_code=409, detail="Finished Android tests cannot be cancelled")
    now = utc_now()
    with get_connection() as connection:
        if task["status"] == "queued":
            connection.execute(
                "UPDATE android_test_jobs SET status='cancelled', cancel_requested=1, completed_at=?, updated_at=? WHERE id=?",
                (now, now, task_id),
            )
        else:
            connection.execute(
                "UPDATE android_test_jobs SET cancel_requested=1, updated_at=? WHERE id=?",
                (now, task_id),
            )
    return _serialize(_get_job(task_id)) or {}


@router.post("/android-tests/{task_id}/pause")
def pause_android_test(task_id: int) -> dict[str, Any]:
    task = _get_job(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    if task["status"] not in {"claimed", "running", "paused"}:
        raise HTTPException(status_code=409, detail="Only claimed or running Android tests can be paused")
    now = utc_now()
    with get_connection() as connection:
        connection.execute(
            "UPDATE android_test_jobs SET status='paused', pause_requested=1, updated_at=? WHERE id=?",
            (now, task_id),
        )
    return _serialize(_get_job(task_id)) or {}


@router.post("/android-tests/{task_id}/resume")
def resume_android_test(task_id: int) -> dict[str, Any]:
    task = _get_job(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    if task["status"] != "paused":
        raise HTTPException(status_code=409, detail="Only paused Android tests can be resumed")
    with get_connection() as connection:
        connection.execute(
            "UPDATE android_test_jobs SET status='running', pause_requested=0, updated_at=? WHERE id=?",
            (utc_now(), task_id),
        )
    return _serialize(_get_job(task_id)) or {}


@router.post("/android-tests/{task_id}/false-positives")
def mark_android_false_positive(task_id: int, rule: AndroidFalsePositive) -> dict[str, Any]:
    if _get_job(task_id) is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    task = _get_job(task_id)
    assert task is not None
    with get_connection() as connection:
        connection.execute(
            """INSERT INTO android_false_positive_rules (task_id, fingerprint, error_type, apk_sha256, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT(task_id, fingerprint, error_type)
            DO UPDATE SET apk_sha256=excluded.apk_sha256, note=excluded.note""",
            (task_id, rule.fingerprint, rule.error_type, task["sha256"], rule.note, utc_now()),
        )
    _render_android_task_report(task_id)
    return _serialize(_get_job(task_id), include_events=True) or {}


@router.get("/android-tests")
def list_android_tests(limit: int = 20) -> list[dict[str, Any]]:
    limit = max(1, min(limit, 100))
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM android_test_jobs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    return [_serialize(row) or {} for row in rows]


@router.delete("/android-tests/{task_id}")
def delete_android_test(task_id: int) -> None:
    task = _get_job(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    if _has_active_lease(task):
        raise HTTPException(status_code=409, detail="Cancel the active Android test before deleting it")
    with get_connection() as connection:
        connection.execute("DELETE FROM android_test_events WHERE task_id=?", (task_id,))
        connection.execute("DELETE FROM android_test_state_transitions WHERE task_id=?", (task_id,))
        connection.execute("DELETE FROM android_false_positive_rules WHERE task_id=?", (task_id,))
        connection.execute("DELETE FROM android_test_jobs WHERE id=?", (task_id,))
    _delete_task_dir(task_id)


@router.get("/android-tests/{task_id}/artifacts/{artifact_name:path}")
def get_android_artifact(task_id: int, artifact_name: str) -> FileResponse:
    if _get_job(task_id) is None:
        raise HTTPException(status_code=404, detail="Android test not found")
    root = (_task_dir(task_id) / "artifacts").resolve()
    requested = (root / artifact_name).resolve()
    if root not in requested.parents or not requested.is_file():
        raise HTTPException(status_code=404, detail="Artifact not found")
    return FileResponse(requested)


@router.post("/android-worker/tasks/claim", dependencies=[Depends(require_android_worker_token)])
def claim_android_test(identity: AndroidWorkerIdentity) -> dict[str, Any] | None:
    now = datetime.now(timezone.utc)
    lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
    with get_connection() as connection:
        connection.execute("BEGIN IMMEDIATE")
        row = connection.execute(
            """SELECT * FROM android_test_jobs AS candidate
            WHERE (candidate.device_id IS NULL OR ? IS NULL OR candidate.device_id = ?)
            AND (candidate.status = 'queued' OR (candidate.status IN ('claimed', 'running', 'paused') AND candidate.lease_expires_at < ?))
            AND NOT EXISTS (
                SELECT 1 FROM android_test_jobs AS active
                WHERE active.device_id = candidate.device_id
                AND active.id != candidate.id
                AND active.status IN ('claimed', 'running', 'paused')
                AND active.lease_expires_at >= ?
            )
            ORDER BY candidate.created_at LIMIT 1""",
            (identity.device_id, identity.device_id, now.isoformat(), now.isoformat()),
        ).fetchone()
        if row is None:
            return None
        connection.execute(
            """UPDATE android_test_jobs SET status='claimed', worker_id=?, lease_expires_at=?,
            started_at=COALESCE(started_at, ?), updated_at=? WHERE id=?""",
            (identity.worker_id, lease, now.isoformat(), now.isoformat(), row["id"]),
        )
        claimed = connection.execute("SELECT * FROM android_test_jobs WHERE id=?", (row["id"],)).fetchone()
    return _serialize(claimed)


@router.get("/android-worker/tasks/{task_id}/apk", dependencies=[Depends(require_android_worker_token)])
def download_android_apk(task_id: int, worker_id: str) -> FileResponse:
    row = _owned_job(task_id, worker_id)
    path = Path(row["apk_path"])
    if not path.is_file():
        raise HTTPException(status_code=404, detail="APK not found")
    return FileResponse(path, filename=row["filename"], media_type="application/vnd.android.package-archive")


@router.post("/android-worker/tasks/{task_id}/heartbeat", dependencies=[Depends(require_android_worker_token)])
def heartbeat_android_test(task_id: int, identity: AndroidWorkerIdentity) -> dict[str, Any]:
    task = _owned_job(task_id, identity.worker_id)
    now = datetime.now(timezone.utc)
    lease = (now + timedelta(seconds=LEASE_SECONDS)).isoformat()
    with get_connection() as connection:
        current_status = "paused" if task["pause_requested"] else "running"
        connection.execute("UPDATE android_test_jobs SET status=?, lease_expires_at=?, updated_at=? WHERE id=?", (current_status, lease, now.isoformat(), task_id))
    return {"task_id": task_id, "status": current_status, "lease_expires_at": lease, "cancel_requested": bool(task["cancel_requested"]), "pause_requested": bool(task["pause_requested"])}


@router.post("/android-worker/tasks/{task_id}/events", dependencies=[Depends(require_android_worker_token)])
def add_android_event(task_id: int, worker_id: str, event: AndroidWorkerEvent) -> dict[str, int]:
    _owned_job(task_id, worker_id)
    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute("INSERT INTO android_test_events (task_id,event_type,message,payload_json,created_at) VALUES (?,?,?,?,?)", (task_id, event.event_type, event.message, json.dumps(event.payload, ensure_ascii=False), timestamp))
        source = event.payload.get("before_state_hash")
        target = event.payload.get("after_state_hash")
        action = event.payload.get("action")
        if event.event_type == "action" and isinstance(source, str) and isinstance(target, str) and isinstance(action, dict):
            action_json = json.dumps(action, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            connection.execute(
                """INSERT INTO android_test_state_transitions
                (task_id, source_state_hash, target_state_hash, action_json, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(task_id, source_state_hash, target_state_hash, action_json)
                DO UPDATE SET observed_count=observed_count+1, updated_at=excluded.updated_at""",
                (task_id, source, target, action_json, timestamp, timestamp),
            )
    return {"event_id": int(cursor.lastrowid)}


@router.post("/android-worker/tasks/{task_id}/artifacts", dependencies=[Depends(require_android_worker_token)])
async def upload_android_artifact(task_id: int, worker_id: str = Form(...), artifact: UploadFile = File(...)) -> dict[str, str]:
    _owned_job(task_id, worker_id)
    filename = Path(artifact.filename or "artifact.bin").name
    artifact_dir = _task_dir(task_id) / "artifacts"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    target = artifact_dir / filename
    with target.open("wb") as output:
        while chunk := await artifact.read(1024 * 1024):
            output.write(chunk)
    return {"name": filename, "url": f"/api/android-tests/{task_id}/artifacts/{filename}"}


@router.post("/android-worker/tasks/{task_id}/complete", dependencies=[Depends(require_android_worker_token)])
def complete_android_test(task_id: int, worker_id: str, completion: AndroidWorkerCompletion) -> dict[str, Any]:
    _owned_job(task_id, worker_id)
    from ai.analyzer import analyze_errors
    errors = completion.result.get("errors", []) if isinstance(completion.result, dict) else []
    normalized_errors = [
        {"index": index, "type": item.get("type", "android"), "message": item.get("detail", item.get("message", "")), "target": item.get("state_hash", "")}
        for index, item in enumerate(errors, start=1) if isinstance(item, dict)
    ]
    ai_analysis = analyze_errors(f"Android APK task #{task_id}", normalized_errors, [])
    now = utc_now()
    with get_connection() as connection:
        connection.execute("UPDATE android_test_jobs SET status=?, result_json=?, ai_analysis_json=?, error_message=?, lease_expires_at=NULL, completed_at=?, updated_at=? WHERE id=?", (completion.status, json.dumps(completion.result, ensure_ascii=False), json.dumps(ai_analysis, ensure_ascii=False), completion.error_message, now, now, task_id))
    _render_android_task_report(task_id)
    return _serialize(_get_job(task_id)) or {}


def _render_android_task_report(task_id: int) -> None:
    task = _serialize(_get_job(task_id), include_events=True) or {}
    render_android_report(task, task.get("events", []), _task_dir(task_id) / "artifacts" / "report.html")
