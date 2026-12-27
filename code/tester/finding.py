from typing import Any, Literal
from pydantic import BaseModel, Field

FindingStatus = Literal["potential", "confirmed", "false_positive"]
FindingSeverity = Literal["critical", "high", "medium", "low", "info"]

class Finding(BaseModel):
    id: str
    task_id: str | int
    type: str = "security"
    category: str
    severity: FindingSeverity = "info"
    title: str
    description: str
    evidence: list[Any] = Field(default_factory=list)
    steps: list[str] = Field(default_factory=list)
    source: str
    status: FindingStatus = "potential"
