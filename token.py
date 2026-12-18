import pygame as pg
from setup import App, display_text, scale_pos
import math

class Token:
    def __init__(self, center_pos, seat_number):
        self.size = scale_pos(80, 80)
        self.rect = pg.rect.Rect((center_pos[0] - self.size [0] // 2, center_pos[1] - self.size[1] // 2), self.size)
        self.character = None
        self.seat_num = seat_number

    def update(self):
        self.size = scale_pos(80, 80)
        angle = (self.seat_num - 1 / len(App.seats)) * 2 * math.pi - (math.pi / 2)
        print("update angle = " + str(angle))
        token_x = round(800 * App.window_scale) + math.cos(angle) * round(280 * App.window_scale)
        print("update token x = " + str(token_x))
        token_y = round(450 * App.window_scale) + math.sin(angle) * round(280 * App.window_scale)
        print("update token y = " + str(token_y))
        self.rect = pg.rect.Rect((token_x - self.size[0] // 2, token_y - self.size[1] // 2), self.size)

    def draw(self):
        # Draw Token Background and Border
        pg.draw.rect(App.window, App.light_background, self.rect, border_radius=5)
        pg.draw.rect(App.window, App.accent, self.rect, 3, 5)
        # Write Seat Number
        display_text([str(self.seat_num)], (self.rect.left + 6, self.rect.top + 6), 12)