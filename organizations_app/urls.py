from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('post_task/', views.post_task, name='post_task'),
    path('edit_task/<int:task_id>/', views.edit_task, name='edit_task'), 
]
