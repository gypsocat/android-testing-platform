from datetime import datetime
from typing import Literal

from pydantic import AnyHttpUrl, BaseModel, ConfigDict


TaskStatus = Literal["pending", "running", "completed", "failed"]
TaskType = Literal["web", "software", "android"]


class TaskCreate(BaseModel):
    url: AnyHttpUrl
    test_type: TaskType = "web"


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    test_type: TaskType = "web"
    status: TaskStatus
    error_message: str | None = None
    report_path: str | None = None
    artifacts_path: str | None = None
    errors_path: str | None = None
    error_count: int = 0
    created_at: datetime
    updated_at: datetime
