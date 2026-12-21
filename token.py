import pygame as pg
from setup import App, display_text, scale_pos
import math

class Token:
    def __init__(self, center_pos, seat_number = None):
        self.size = scale_pos(80, 80)
        self.rect = pg.rect.Rect((center_pos[0] - self.size [0] // 2, center_pos[1] - self.size[1] // 2), self.size)
        self.character = None
        self.alignment = None
        self.seat_num = seat_number

    def update(self):
        self.size = scale_pos(80, 80)
        token_x = round((self.rect.centerx / App.prev_scale) * App.window_scale)
        token_y = round((self.rect.centery / App.prev_scale) * App.window_scale)
        angle = None
        if self.seat_num and self.seat_num != "ST":
            angle = ((self.seat_num - 1) / len(App.seats)) * 2 * math.pi - (math.pi / 2)
            token_x = round(800 * App.window_scale) + math.cos(angle) * round(280 * App.window_scale)
            token_y = round(450 * App.window_scale) + math.sin(angle) * round(280 * App.window_scale)
        self.rect = pg.rect.Rect((token_x - self.size[0] // 2, token_y - self.size[1] // 2), self.size)
        return angle, round(280 * App.window_scale)

    def draw(self):
        # Draw Token Background and Border
        if self.seat_num != "ST" or self.rect.collidepoint(pg.mouse.get_pos()) or self.character:
            pg.draw.rect(App.window, App.dark_background, self.rect, border_radius=5)
            pg.draw.rect(App.window, App.accent, self.rect, 3, 5)
        # Write Seat Number
        if self.seat_num and self.seat_num != "ST":
            display_text([str(self.seat_num)], (self.rect.left + 6, self.rect.top + 6), 12)