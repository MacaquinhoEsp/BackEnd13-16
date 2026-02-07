from django.db import models
from django.contrib.auth.models import User

class Game(models.Model):
    GAME_STATES = [
        ('WAITING', 'Esperando jugador'),
        ('ACTIVE', 'Activa'),
        ('X_WON', 'Ganó X'),
        ('O_WON', 'Ganó O'), 
        ('TIE', 'Empate'),
    ]
    
    room_name = models.CharField(max_length=100, unique=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_games')
    player2 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='joined_games')
    board = models.CharField(max_length=9, default=' ' * 9)
    current_player = models.CharField(max_length=1, default='X')
    game_state = models.CharField(max_length=10, choices=GAME_STATES, default='WAITING')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.room_name} - {self.owner.username}"
    
    def get_player_symbol(self, user):
        """Determina qué símbolo usa cada jugador"""
        if user == self.owner:
            return 'X'
        elif user == self.player2:
            return 'O'
        return None
    
    def is_player(self, user):
        """Verifica si el usuario es jugador"""
        return user in [self.owner, self.player2]
    
    def can_join(self, user):
        """Verifica si el usuario puede unirse"""
        return (self.player2 is None and 
                user != self.owner and 
                self.game_state == 'WAITING')
    
    def join_game(self, user):
        """Permite a un usuario unirse como segundo jugador"""
        if self.can_join(user):
            self.player2 = user
            self.game_state = 'ACTIVE'
            self.save()
            return True
        return False
    
    def get_board_display(self):
        return [self.board[i] for i in range(9)]
    
    def make_move(self, position, player_symbol):
        if self.game_state != 'ACTIVE':
            return False
            
        board_list = list(self.board)
        if 0 <= position < 9 and board_list[position] == ' ' and player_symbol == self.current_player:
            board_list[position] = player_symbol
            self.board = ''.join(board_list)
            self.check_winner()
            
            if self.game_state == 'ACTIVE':
                self.current_player = 'O' if player_symbol == 'X' else 'X'
            return True
        return False
    
    def check_winner(self):
        board = self.board
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        
        for combo in winning_combinations:
            if board[combo[0]] != ' ' and board[combo[0]] == board[combo[1]] == board[combo[2]]:
                self.game_state = 'X_WON' if board[combo[0]] == 'X' else 'O_WON'
                return
        
        if ' ' not in board:
            self.game_state = 'TIE'