import asyncio
import numpy as np
from .models import JiraTask

class JiraService:
    def __init__(self):
        self.db: dict[str, JiraTask] = {}

    async def create_task(self, data: dict) -> JiraTask:
        simulated_delay = np.random.uniform(0.05, 0.2) 
        await asyncio.sleep(simulated_delay)
        task = JiraTask(**data)
        task.processing_time = simulated_delay
        self.db[task.id] = task
        return task

    async def get_all_tasks(self) -> list[JiraTask]:
        return list(self.db.values())

    def get_task_by_id(self, task_id: str) -> JiraTask | None:
        return self.db.get(task_id)

    def update_task(self, task_id: str, update_data: dict) -> JiraTask | None:
        if task_id not in self.db:
            return None
        current_data = self.db[task_id].model_dump()
        # Only update fields that are not None
        current_data.update({k: v for k, v in update_data.items() if v is not None})
        self.db[task_id] = JiraTask(**current_data)
        return self.db[task_id]

    def delete_task(self, task_id: str) -> bool:
        if task_id in self.db:
            del self.db[task_id]
            return True
        return False

    def get_velocity_metrics(self) -> dict:
        times = [t.processing_time for t in self.db.values()]
        if not times:
            return {"message": "No data available yet"}
        data = np.array(times)
        return {
            "average_velocity": float(np.mean(data)),
            "standard_deviation": float(np.std(data)),
            "total_count": len(times)
        }