from django.urls import path
from . import views

app_name = 'games'

urlpatterns = [
    path('', views.game_list, name='game_list'),
    path('new/', views.create_game, name='create_game'),
    path('<str:room_name>/', views.game_detail, name='game_detail'),
    path('<str:room_name>/join/', views.join_game, name='join_game'),  # ✅ AGREGAR ESTA LÍNEA
]