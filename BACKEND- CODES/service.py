class JiraService:
    def __init__(self):
        # This acts as our "Database" for this exercise
        self.db = {}

    def create_task(self, task_data: dict):
        """Validates and saves a task."""
        try:
            task = JiraTask(**task_data)
            self.db[task.id] = task
            return task
        except Exception as e:
            return {"error": str(e)}

    def get_all_tasks(self):
        return list(self.db.values())

    def update_status(self, task_id: str, new_status: Status):
        if task_id in self.db:
            self.db[task_id].status = new_status
            return self.db[task_id]
        return None