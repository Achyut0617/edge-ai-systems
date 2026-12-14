from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class TaskStatus(StrEnum):
    RECEIVED = "received"
    PLANNING = "planning"
    AWAITING_APPROVAL = "awaiting_approval"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    REJECTED = "rejected"


class TaskRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    source: str = "text"
    session_id: str | None = None


class TaskRecord(BaseModel):
    task_id: str
    text: str
    source: str
    status: TaskStatus
    created_at: str = Field(default_factory=lambda: datetime.now(UTC).isoformat())
    result: str | None = None
