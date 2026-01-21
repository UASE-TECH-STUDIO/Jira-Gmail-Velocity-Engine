# C:\Users\USER\Desktop\jira_velocity_project\dashboard\urls.py
from django.urls import path
from . import views  # This looks in dashboard/views.py

urlpatterns = [
    # Use views.dashboard_home to avoid NameErrors
    path('', views.dashboard_home, name='dashboard_home'),
]