from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('post_task/', views.post_task, name='post_task'),
    path('edit_task/<int:task_id>/', views.edit_task, name='edit_task'), 
    path('logout/', views.logout_view, name='logout'),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('delete-account/', views.delete_account, name='delete_account'),
    path('applications/', views.applications_list, name='applications_list'),
    path('applications/<int:application_id>/<str:status>/', views.update_application_status, name='update_application_status'),
    path('volunteer/<int:volunteer_id>/', views.view_volunteer_profile, name='org_view_volunteer_profile'),

]
