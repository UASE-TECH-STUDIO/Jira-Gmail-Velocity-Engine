from fastapi import FastAPI, HTTPException, status, Path
from .models import JiraTask, TaskCreate, TaskUpdate
from .service import JiraService

app = FastAPI(title="Jira-Gmail Velocity Engine")
service = JiraService()

@app.get("/")
async def root():
    return {"status": "Engine Operational", "version": "1.0.0"}

@app.post("/tasks", response_model=JiraTask, status_code=status.HTTP_201_CREATED)
async def add_task(payload: TaskCreate):
    return await service.create_task(payload.model_dump())

@app.get("/tasks", response_model=list[JiraTask])
async def list_tasks():
    return await service.get_all_tasks()

@app.get("/tasks/{task_id}", response_model=JiraTask)
async def get_task(task_id: str = Path(..., min_length=1)):
    task = service.get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=JiraTask)
async def update_task(task_id: str, payload: TaskUpdate):
    updated = service.update_task(task_id, payload.model_dump())
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str):
    if not service.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return None

@app.get("/analytics")
def get_performance_metrics():
    return service.get_velocity_metrics()