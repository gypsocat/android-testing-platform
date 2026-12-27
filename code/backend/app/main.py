from contextlib import asynccontextmanager
import json
import os
import shutil
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, HTTPException, Query, UploadFile, File, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from reports.generator import generate_report
from ai.analyzer import analyze_artifacts
from .db import create_task, get_connection, get_task, init_db, list_tasks, recover_interrupted_tasks, update_task
from .schemas import TaskCreate, TaskResponse
from .software_tests import init_software_test_db, router as software_tests_router
from .android_tests import init_android_test_db, router as android_tests_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    init_software_test_db()
    init_android_test_db()
    recover_interrupted_tasks()
    yield


app = FastAPI(
    title="AI Software Test Lab API",
    version="0.1.0",
    description="Local API for Web, Windows EXE, and Android APK testing.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(software_tests_router)
app.include_router(android_tests_router)

WEB_TEST_ROOT = Path(__file__).resolve().parents[2] / "reports" / "runs"


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "backend"}


@app.get("/api/ai/status")
def get_ai_status() -> dict:
    enabled = os.getenv("AI_ENABLED", "true").lower() in {"true", "1", "yes"}
    return {"enabled": enabled, "configured": enabled and bool(os.getenv("AI_API_KEY")), "model": os.getenv("AI_MODEL", "deepseek-chat")}


@app.post(
    "/api/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_test_task(payload: TaskCreate) -> TaskResponse:
    if payload.test_type != "web":
        raise HTTPException(status_code=400, detail="software/android 任务请使用对应文件上传接口")
    task = create_task(str(payload.url), "web")
    return task


@app.post("/api/software-tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_software_task(file: UploadFile = File(...)) -> TaskResponse:
    filename = Path(file.filename or "").name
    if Path(filename).suffix.lower() not in {".exe", ".msi"}:
        raise HTTPException(status_code=400, detail="仅支持 .exe 或 .msi 文件")
    task = create_task(filename, "software")
    artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task["id"])
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    target = artifacts_dir / filename
    size = 0
    with target.open("wb") as output:
        while chunk := await file.read(1024 * 1024):
            size += len(chunk)
            if size > 200 * 1024 * 1024:
                target.unlink(missing_ok=True)
                raise HTTPException(status_code=413, detail="文件不能超过 200 MB")
            output.write(chunk)
    updated = update_task(task["id"], status="pending", artifacts_path=str(artifacts_dir))
    return updated or task


def execute_task(task_id: int, url: str, test_type: str = "web") -> None:
    try:
        if test_type == "software":
            from tester.software.software_engine import SoftwareSecurityEngine
            artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(task_id)
            target = artifacts_dir / Path(url).name
            result = SoftwareSecurityEngine(str(target), artifacts_dir).run()
            errors = [{"index": i + 1, "type": finding["category"], "message": finding["description"], "url": url} for i, finding in enumerate(result["findings"])]
            (artifacts_dir / "errors.json").write_text(json.dumps(errors, ensure_ascii=False, indent=2), encoding="utf-8")
            (artifacts_dir / "steps.json").write_text("[]", encoding="utf-8")
            analyze_artifacts(url, artifacts_dir)
            artifact_dir = artifacts_dir
            error_count = len(errors)
        else:
            from tester.runner import run_test
            result = run_test(url=url, task_id=task_id, output_root=Path(__file__).resolve().parents[2] / "reports" / "runs")
            analyze_artifacts(url, result.artifacts_dir)
            artifact_dir = result.artifacts_dir
            error_count = len(result.errors)
        report_path = generate_report(
            task_id=task_id,
            url=url,
            artifacts_dir=artifact_dir,
        )
        update_task(
            task_id,
            status="completed",
            artifacts_path=str(artifact_dir),
            errors_path=str(artifact_dir / "errors.json"),
            error_count=error_count,
            report_path=str(report_path),
        )
    except Exception as exc:
        artifacts_dir = Path(__file__).resolve().parents[2] / "reports" / "runs" / str(
            task_id
        )
        errors_path = artifacts_dir / "errors.json"
        error_count = 0
        if errors_path.exists():
            try:
                error_count = len(
                    json.loads(errors_path.read_text(encoding="utf-8"))
                )
            except (OSError, json.JSONDecodeError):
                pass
        report_path = None
        if artifacts_dir.exists():
            try:
                analyze_artifacts(url, artifacts_dir)
                report_path = generate_report(
                    task_id=task_id,
                    url=url,
                    artifacts_dir=artifacts_dir,
                    status="failed",
                )
            except Exception:
                pass
        update_task(
            task_id,
            status="failed",
            error_message=str(exc),
            artifacts_path=str(artifacts_dir) if artifacts_dir.exists() else None,
            errors_path=str(errors_path) if errors_path.exists() else None,
            error_count=error_count,
            report_path=str(report_path) if report_path else None,
        )


@app.post(
    "/api/tasks/{task_id}/run",
    response_model=TaskResponse,
)
def run_test_task(task_id: int, background_tasks: BackgroundTasks) -> TaskResponse:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test task not found",
        )
    if task["status"] == "running":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Test task is already running",
        )
    updated_task = update_task(
        task_id,
        status="running",
        error_message=None,
        artifacts_path=None,
        report_path=None,
        errors_path=None,
        error_count=0,
    )
    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test task not found",
        )
    background_tasks.add_task(execute_task, task_id, task["url"], task.get("test_type", "web"))
    return updated_task


@app.get("/api/tasks", response_model=list[TaskResponse])
def get_test_tasks(
    limit: int = Query(default=20, ge=1, le=100),
) -> list[TaskResponse]:
    return list_tasks(limit)


@app.get("/api/tasks/{task_id}", response_model=TaskResponse)
def get_test_task(task_id: int) -> TaskResponse:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test task not found",
        )
    return task


@app.delete("/api/tasks/{task_id}")
def delete_test_task(task_id: int) -> None:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Test task not found")
    if task["status"] == "running":
        raise HTTPException(status_code=409, detail="Wait for the active test to finish before deleting it")
    artifact_dir = WEB_TEST_ROOT / str(task_id)
    with get_connection() as connection:
        connection.execute("DELETE FROM test_tasks WHERE id=?", (task_id,))
    if artifact_dir.parent.resolve() == WEB_TEST_ROOT.resolve() and artifact_dir.is_dir():
        shutil.rmtree(artifact_dir)


@app.get("/api/tasks/{task_id}/report")
def get_test_report(task_id: int) -> FileResponse:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test task not found",
        )
    report_path = task.get("report_path")
    if not report_path or not Path(report_path).is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test report is not available",
        )
    return FileResponse(
        report_path,
        media_type="text/html",
    )


@app.get("/api/tasks/{task_id}/results")
def get_test_results(task_id: int) -> dict:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Test task not found")
    result = {"task": task, "steps": [], "errors": [], "analysis": None}
    if task.get("artifacts_path"):
        for name in ("steps", "errors", "analysis"):
            try:
                value = json.loads(
                    (Path(task["artifacts_path"]) / f"{name}.json").read_text(encoding="utf-8")
                )
                if name == "analysis":
                    result[name] = value if isinstance(value, dict) else None
                else:
                    result[name] = value if isinstance(value, list) else []
            except (OSError, json.JSONDecodeError):
                pass
        if task.get("test_type") == "software":
            try:
                result["software"] = json.loads((Path(task["artifacts_path"]) / "software_results.json").read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                result["software"] = None
    return result


@app.get("/api/tasks/{task_id}/artifacts/{artifact_name:path}")
def get_test_artifact(task_id: int, artifact_name: str) -> FileResponse:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test task not found",
        )
    artifacts_path = task.get("artifacts_path")
    if not artifacts_path:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test artifacts are not available",
        )

    artifacts_dir = Path(artifacts_path).resolve()
    requested_path = (artifacts_dir / artifact_name).resolve()
    if artifacts_dir not in requested_path.parents or not requested_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test artifact not found",
        )
    return FileResponse(requested_path)
