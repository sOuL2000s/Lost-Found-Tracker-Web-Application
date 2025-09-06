# items/urls.py

from django.urls import path
from . import views

app_name = 'items'

urlpatterns = [
    path('', views.item_list, name='item_list'), # Now at /items/
    path('<int:pk>/', views.item_detail, name='item_detail'), # Now at /items/<pk>/
]