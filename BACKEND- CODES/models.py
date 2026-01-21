from pydantic import BaseModel, Field, validator
from uuid import uuid4
from datetime import datetime
from enum import Enum

class Status(str, Enum):
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"

class JiraTask(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4())[:8])
    title: str
    description: str
    status: Status = Status.TODO
    created_at: datetime = Field(default_factory=datetime.now)

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v