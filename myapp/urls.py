from django.urls import path
from . import views

app_name = "myapp"

urlpatterns = [
    path('', views.homepage, name='home'),
    path('myapp/', views.myapp_view, name='myapp'),
    path('myapp/users/', views.user_list, name='user_list'),
    path('myapp/person/<slug:slug>/', views.person_detail, name='person_detail'),
    path('myapp/products/', views.product_list_view, name='product_list'),
]