from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Game
from .forms import GameForm

@login_required
def game_list(request):
    active_games = Game.objects.filter(game_state__in=['WAITING', 'ACTIVE']).order_by('-created_at')
    return render(request, 'games/game_list.html', {
        'active_games': active_games
    })

@login_required
def create_game(request):
    if request.method == 'POST':
        form = GameForm(request.POST)
        if form.is_valid():
            game = form.save(commit=False)
            game.owner = request.user
            game.save()
            messages.success(request, f'Sala "{game.room_name}" creada!')
            return redirect('games:game_detail', room_name=game.room_name)
    else:
        form = GameForm()
    return render(request, 'games/create_game.html', {'form': form})

@login_required
def game_detail(request, room_name):
    game = get_object_or_404(Game, room_name=room_name)
    is_player = game.is_player(request.user)
    player_symbol = game.get_player_symbol(request.user)
    
    # Pasar datos para WebSocket
    game_data = {
        'room_name': game.room_name,
        'user_id': request.user.id,
        'username': request.user.username,
        'is_player': is_player,
        'player_symbol': player_symbol,
        'game_state': game.game_state,
        'board': game.get_board_display(),
        'current_player': game.current_player,
        'players': {
            'X': game.owner.username,
            'O': game.player2.username if game.player2 else None
        }
    }
    
    return render(request, 'games/game_detail.html', {
        'game': game,
        'game_data': game_data,
        'is_player': is_player,
        'player_symbol': player_symbol
    })

@login_required
def join_game(request, room_name):
    """Vista para unirse a una partida existente"""
    game = get_object_or_404(Game, room_name=room_name)
    
    if game.can_join(request.user):
        game.join_game(request.user)
        messages.success(request, f'¡Te has unido a la partida "{game.room_name}" como jugador O!')
        return redirect('games:game_detail', room_name=room_name)
    else:
        messages.error(request, 'No puedes unirte a esta partida')
        return redirect('games:game_list')