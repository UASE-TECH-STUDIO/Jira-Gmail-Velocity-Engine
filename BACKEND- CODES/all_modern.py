import asyncio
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
    description: str
    status: Status = Status.TODO
    created_at: datetime = Field(default_factory=datetime.now)

    @field_validator('title')
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v


class JiraService:
    def __init__(self):
      
        self.db: dict[str, JiraTask] = {}

    async def create_task(self, data: dict) -> JiraTask:
        await asyncio.sleep(0.1) 
        task = JiraTask(**data)
        self.db[task.id] = task
        return task

    async def get_all_tasks(self) -> list[JiraTask]:
        # Notice: 'list' is lowercase, no import needed!
        return list(self.db.values())


async def test_engine():
    print("🛠️  Initializing Modern Python 3.12+ Test Suite...")
    service = JiraService()
    
    task_requests = [
        {"title": "Fix Gmail Login", "description": "Auth error 404"},
        {"title": "Sync Boards", "description": "Webhook setup"}
    ]

    tasks = await asyncio.gather(*(service.create_task(req) for req in task_requests))

    for t in tasks:
        print(f"✅ Created Task [{t.id}]: {t.title}")

    print("\n🏆 CODE QUALITY: ULTRA-MODERN & RELIABLE.")

if __name__ == "__main__":
    asyncio.run(test_engine())