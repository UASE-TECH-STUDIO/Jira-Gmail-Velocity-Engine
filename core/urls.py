# C:\Users\USER\Desktop\jira_velocity_project\core\urls.py
from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')), # This is perfect
]