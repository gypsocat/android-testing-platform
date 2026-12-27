from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import Any


SUPPORTED_TASK_TYPES = {"web", "software", "android"}


BACKEND_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = BACKEND_ROOT / "data" / "app.sqlite3"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_connection() -> sqlite3.Connection:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS test_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                test_type TEXT NOT NULL DEFAULT 'web',
                status TEXT NOT NULL DEFAULT 'pending',
                error_message TEXT,
                report_path TEXT,
                errors_path TEXT,
                error_count INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        columns = {
            row["name"]
            for row in connection.execute("PRAGMA table_info(test_tasks)").fetchall()
        }
        if "artifacts_path" not in columns:
            connection.execute(
                "ALTER TABLE test_tasks ADD COLUMN artifacts_path TEXT"
            )
        if "errors_path" not in columns:
            connection.execute(
                "ALTER TABLE test_tasks ADD COLUMN errors_path TEXT"
            )
        if "error_count" not in columns:
            connection.execute(
                "ALTER TABLE test_tasks ADD COLUMN error_count INTEGER NOT NULL DEFAULT 0"
            )
        if "test_type" not in columns:
            connection.execute("ALTER TABLE test_tasks ADD COLUMN test_type TEXT NOT NULL DEFAULT 'web'")


def recover_interrupted_tasks() -> None:
    with get_connection() as connection:
        connection.execute(
            "UPDATE test_tasks SET status = 'failed', error_message = ?, updated_at = ? WHERE status = 'running'",
            ("后端已重启，请重试测试。", utc_now()),
        )


def create_task(url: str, test_type: str = "web") -> dict[str, Any]:
    if test_type not in SUPPORTED_TASK_TYPES:
        raise ValueError(f"Unsupported test type: {test_type}")
    timestamp = utc_now()
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO test_tasks (url, test_type, status, created_at, updated_at)
            VALUES (?, ?, 'pending', ?, ?)
            """,
            (url, test_type, timestamp, timestamp),
        )
        task_id = cursor.lastrowid

    task = get_task(task_id)
    if task is None:
        raise RuntimeError("Created task could not be loaded")
    return task


def update_task(
    task_id: int,
    *,
    status: str,
    error_message: str | None = None,
    artifacts_path: str | None = None,
    report_path: str | None = None,
    errors_path: str | None = None,
    error_count: int | None = None,
) -> dict[str, Any] | None:
    fields = ["status = ?", "updated_at = ?"]
    values: list[Any] = [status, utc_now()]

    fields.extend(
        [
            "error_message = ?",
            "artifacts_path = ?",
            "report_path = ?",
            "errors_path = ?",
            "error_count = COALESCE(?, error_count)",
        ]
    )
    values.extend(
        [error_message, artifacts_path, report_path, errors_path, error_count]
    )

    values.append(task_id)
    with get_connection() as connection:
        connection.execute(
            f"UPDATE test_tasks SET {', '.join(fields)} WHERE id = ?",
            values,
        )
    return get_task(task_id)


def get_task(task_id: int) -> dict[str, Any] | None:
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM test_tasks WHERE id = ?", (task_id,)
        ).fetchone()
    return dict(row) if row else None


def list_tasks(limit: int = 20) -> list[dict[str, Any]]:
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT * FROM test_tasks
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]
