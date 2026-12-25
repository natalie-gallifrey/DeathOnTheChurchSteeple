import pygame as pg
from setup import App, display_text, scale_pos, refresh_modal_text_boxes, Anchor
import math
from text_box import TextBox
from enum import Enum

class DeadState(Enum):
    ALIVE = 0
    DEAD = 1
    NO_VOTE = 2

def search_characters(text_input):
    App.modal_info[4] = 1
    if text_input != "":
        App.modal_info[3].clear()
        for i in range(len(App.characters)):
            if text_input.upper() in App.characters[i].name.upper():
                App.modal_info[3].append(App.characters[i])
    else:
        App.modal_info[3] = App.characters.copy()

class Token:
    def __init__(self, center_pos, seat_number = None, starting_char = None, alignment = None):
        self.size = scale_pos(80, 80)
        self.rect = pg.rect.Rect((center_pos[0] - self.size [0] // 2, center_pos[1] - self.size[1] // 2), self.size)
        self.character = starting_char
        self.alignment = alignment
        if starting_char and not alignment:
            self.alignment = starting_char.default_alignment
        self.seat_num = seat_number
        self.dead_state = DeadState.ALIVE

    def update(self):
        self.size = scale_pos(80, 80)
        token_x = round((self.rect.centerx / App.prev_scale) * App.window_scale)
        token_y = round((self.rect.centery / App.prev_scale) * App.window_scale)
        angle = None
        if isinstance(self.seat_num, int):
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
        if isinstance(self.seat_num, int):
            display_text([str(self.seat_num)], (self.rect.left + 6, self.rect.top + 6), 12)
        # Draw Token Character
        if self.character:
            App.window.blit(self.character.images[self.alignment], (self.rect.left + 3, self.rect.top - 2))
            display_text([self.character.name], (self.rect.centerx, self.rect.bottom - 10),self.character.font_size, Anchor.BOTTOM_MIDDLE)
        if self.dead_state != DeadState.ALIVE and isinstance(self.seat_num, int):
            pg.draw.rect(App.window, App.accent, pg.rect.Rect((self.rect.centerx - self.size[0] // 6, self.rect.top), (self.size[0] // 3, self.size[1] // 3)))
            if self.dead_state == DeadState.NO_VOTE:
                pg.draw.circle(App.window, App.selected, (self.rect.centerx, self.rect.top + (self.size[1] // 3) // 2), self.size[0] // 6 - 3)
        # Check if Token is clicked
        if App.left_clicked and self.rect.collidepoint(pg.mouse.get_pos()):
            if self.seat_num == "MENU":
                App.left_clicked = False
                App.modal_info[1].character = self.character
                App.modal_info[1].alignment = self.alignment
                refresh_modal_text_boxes()
                App.modal_info = []
                return True
            elif self in App.st_friends:
                App.left_clicked = False
                App.st_friends.remove(self)
            elif self.seat_num == "NPC":
                App.left_clicked = False
                App.st_friends.append(self)
                refresh_modal_text_boxes()
                App.modal_info = []
                return True
            elif not App.modal_info:
                App.left_clicked = False
                refresh_modal_text_boxes()
                App.modal_info = [pg.rect.Rect(scale_pos(300, 200), scale_pos(1000, 500)), self, 0, App.characters.copy(), 1]
                App.text_boxes.append(TextBox("Search Character", scale_pos(1155, 233), scale_pos(135, 30), 14, change=search_characters))
        elif App.right_clicked and self.rect.collidepoint(pg.mouse.get_pos()):
            if self.seat_num == "ST":
                self.character = None
            if self.dead_state == DeadState.ALIVE:
                self.dead_state = DeadState.DEAD
            elif self.dead_state == DeadState.DEAD:
                self.dead_state = DeadState.NO_VOTE
            else:
                self.dead_state = DeadState.ALIVE
        return False