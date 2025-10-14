from django.urls import path
from . import views

urlpatterns = [
    path('volunteer_profile/', views.volunteer_profile, name='volunteer_profile'),
    path('volunteer_edit_profile/', views.volunteer_edit_profile, name='volunteer_edit_profile'),
    path('tasks/', views.task_list, name='task_list'),
    path('applications/', views.my_applications, name='my_applications'),
    path('apply_task/<int:task_id>/', views.apply_task, name='apply_task'),
]
