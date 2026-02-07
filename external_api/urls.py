from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_test_view, name='external_api'),
]