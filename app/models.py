from pydantic import BaseModel, Field, field_validator
from uuid import uuid4
from enum import Enum
from datetime import datetime

class Status(str, Enum):
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"

class JiraTask(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4())[:8])
    title: str
    description: str | None = None
    status: Status = Status.TODO
    created_at: datetime = Field(default_factory=datetime.now)
    processing_time: float = 0.0 

    @field_validator('title')
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v

class TaskCreate(BaseModel):
    title: str
    description: str | None = None

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: Status | None = None