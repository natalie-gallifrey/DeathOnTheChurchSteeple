from setup import *
from token import Token
from player import Player

class Seat:
    def __init__(self, token_pos, seat_num, player_pos):
        # Create Token and Player
        self.token = Token(token_pos, seat_num)
        self.player = Player(player_pos, seat_num)