from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Game

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['room_name', 'owner', 'current_player', 'game_state', 'created_at']
    list_filter = ['game_state', 'created_at']
    search_fields = ['room_name', 'owner__username']