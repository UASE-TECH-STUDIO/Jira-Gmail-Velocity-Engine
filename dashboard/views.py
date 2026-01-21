import requests
from django.shortcuts import render

# The internal URL where FastAPI is running
FASTAPI_BASE_URL = "http://localhost:8000"

def dashboard_home(request):
    """
    Fetches real-time data from FastAPI and renders the management UI.
    """
    tasks = []
    analytics = {}
    
    try:
        # Fetch tasks and analytics from the FastAPI endpoints
        tasks_res = requests.get(f"{FASTAPI_BASE_URL}/tasks", timeout=5)
        analytics_res = requests.get(f"{FASTAPI_BASE_URL}/analytics", timeout=5)
        
        if tasks_res.status_code == 200:
            tasks = tasks_res.json()
        if analytics_res.status_code == 200:
            analytics = analytics_res.json()
            
    except requests.exceptions.ConnectionError:
        # Graceful error handling if the API engine is offline
        analytics = {"message": "FastAPI Engine Offline"}

    return render(request, 'index.html', {
        'tasks': tasks,
        'analytics': analytics
    })