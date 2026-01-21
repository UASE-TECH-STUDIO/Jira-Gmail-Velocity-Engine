import pytest
import asyncio
from app.service import JiraService

@pytest.mark.asyncio
async def test_high_velocity_creation():
    service = JiraService()
    # Simulate multiple Gmail notifications arriving at once
    requests = [{"title": f"Task {i}", "description": "Auto-sync"} for i in range(5)]
    
    # Run concurrently
    tasks = await asyncio.gather(*(service.create_task(r) for r in requests))
    
    assert len(tasks) == 5
    assert len(service.db) == 5
    
    # Check if NumPy analytics are working
    metrics = service.get_velocity_metrics()
    assert "average_velocity" in metrics