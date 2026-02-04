from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    # Dashboard / Login / Signup
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Task CRUD
    path('update_task/<str:pk>/', views.update_task, name="update_task"),
    path('delete_task/<str:pk>/', views.delete_task, name="delete_task"),

    # Profile (This is the line you were missing!)
    path('profile/', views.profile_view, name='profile'),
]
