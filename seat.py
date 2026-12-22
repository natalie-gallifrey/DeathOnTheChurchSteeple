from setup import *
from token import Token
from player import Player

class Seat:
    def __init__(self, token_pos, seat_num, player_pos, angle, radius):
        # Create Token and Player
        self.token = Token(token_pos, seat_num)
        self.player = Player(player_pos, seat_num, self.token)
        self.angle = angle
        self.token_radius = radius
        self.reminders = []