# accounts/urls.py

from django.urls import path
from . import views
# from django.contrib.auth import views as auth_views # Use Django's built-in views for password reset later

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_request, name='register'),
    path('login/', views.login_request, name='login'),
    path('logout/', views.logout_request, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('post-item/', views.post_item_view, name='post_item'),
]