from django.urls import path
from . import views
from organizations_app.views import signup_organization
from volunteers_app.views import signup_volunteer

urlpatterns = [
    path('signup_organization/', signup_organization, name='signup_organization'),
    path('signup_volunteer/', signup_volunteer, name='signup_volunteer'),
    path('login/<str:role>/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),   

]
#path('logout/', views.logout_view, name='logout'),
