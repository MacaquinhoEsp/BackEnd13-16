from django.urls import path
from . import views

urlpatterns = [
    path('status/', views.get_server_status, name='api_status'),
    path('errors/', views.get_errors, name='api_errors'),
    path('errors/<int:code>/', views.get_error_from_code, name='api_error_code'),
    path('errors/create/', views.create_error, name='api_create_error'),
    path('errors/<int:id>/', views.error_update_delete, name='api_error_update_delete'),
]