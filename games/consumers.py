import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import Game

class GameConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'game_{self.room_name}'
        
        # Unirse al grupo
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
        
        # Enviar estado actual del juego
        game_data = await self.get_game_data()
        if game_data:
            await self.send(text_data=json.dumps({
                'type': 'game_state',
                'data': game_data
            }))

    async def disconnect(self, close_code):
        # Salir del grupo
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type')
        
        if message_type == 'join_game':
            await self.handle_join_game(data)
        elif message_type == 'make_move':
            await self.handle_make_move(data)
        elif message_type == 'chat_message':
            await self.handle_chat_message(data)

    async def handle_join_game(self, data):
        user_id = data.get('user_id')
        success = await self.join_game(user_id)
        
        if success:
            game_data = await self.get_game_data()
            # Enviar a todos en el grupo
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'game_update',
                    'data': game_data
                }
            )

    async def handle_make_move(self, data):
        user_id = data.get('user_id')
        position = data.get('position')
        
        success = await self.make_move(user_id, position)
        
        if success:
            game_data = await self.get_game_data()
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'game_update',
                    'data': game_data
                }
            )

    async def handle_chat_message(self, data):
        username = data.get('username')
        message = data.get('message')
        timestamp = data.get('timestamp')
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'username': username,
                'message': message,
                'timestamp': timestamp
            }
        )

    async def game_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'game_update',
            'data': event['data']
        }))

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'chat_message',
            'username': event['username'],
            'message': event['message'],
            'timestamp': event['timestamp']
        }))

    @database_sync_to_async
    def get_game_data(self):
        try:
            game = Game.objects.get(room_name=self.room_name)
            return {
                'room_name': game.room_name,
                'owner': game.owner.username,
                'player2': game.player2.username if game.player2 else None,
                'board': game.board,
                'current_player': game.current_player,
                'game_state': game.game_state,
                'players': {
                    'X': game.owner.username,
                    'O': game.player2.username if game.player2 else None
                }
            }
        except Game.DoesNotExist:
            return None

    @database_sync_to_async
    def join_game(self, user_id):
        try:
            user = User.objects.get(id=user_id)
            game = Game.objects.get(room_name=self.room_name)
            return game.join_game(user)
        except (User.DoesNotExist, Game.DoesNotExist):
            return False

    @database_sync_to_async
    def make_move(self, user_id, position):
        try:
            user = User.objects.get(id=user_id)
            game = Game.objects.get(room_name=self.room_name)
            player_symbol = game.get_player_symbol(user)
            
            if player_symbol and game.current_player == player_symbol:
                return game.make_move(position, player_symbol)
            return False
        except (User.DoesNotExist, Game.DoesNotExist):
            return False