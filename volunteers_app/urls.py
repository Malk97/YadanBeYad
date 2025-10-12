from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.profile_view, name='volunteer_profile'),
    path('dashboard/', views.dashboard_view, name='volunteer_dashboard'),
    path('apply/<int:task_id>/', views.apply_task, name='apply_task'),
]
