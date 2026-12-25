import copy

from setup import *
from text_box import TextBox
from token import Token, DeadState

class Storyteller:
    def __init__(self, st_num):
        self.name = ""
        self.pronoun = ""
        self.image = None
        self.token = Token(scale_pos(66 + 125 * st_num, 195), "ST")
        self.rect = pg.rect.Rect(scale_pos(20 + 125 * st_num, 20), scale_pos(93, 93))
        self.name_rect = pg.rect.Rect(scale_pos(10 + 125 * st_num, 113), scale_pos(115, 42))

    def update(self):
        self.rect = pg.rect.Rect(scale_pos(self.rect.left / App.prev_scale, self.rect.top / App.prev_scale), scale_pos(93, 93))
        self.name_rect = pg.rect.Rect(scale_pos(self.name_rect.left / App.prev_scale, self.name_rect.top / App.prev_scale), scale_pos(115, 42))
        if self.image:
            self.image = pg.transform.smoothscale(NAME_IMAGE[self.name], (round(93 * App.window_scale) - 6, round(93 * App.window_scale) - 6))
        self.token.update()

    def draw(self):
        pg.draw.rect(App.window, App.dark_background, self.rect, border_radius=5)
        if self.image:
            App.window.blit(self.image, (self.rect.left + 3, self.rect.top + 3))
        pg.draw.rect(App.window, App.accent, self.rect, 3, 5)
        pg.draw.rect(App.window, App.dark_background, self.name_rect, border_radius=5)
        pg.draw.rect(App.window, App.accent, self.name_rect, 3, 5)
        display_text([self.name], (self.name_rect.centerx, self.name_rect.top + 10), 12, Anchor.TOP_MIDDLE)
        display_text([self.pronoun], (self.name_rect.centerx, self.name_rect.bottom - 10), 10, Anchor.BOTTOM_MIDDLE)
        self.token.draw()
        if App.left_clicked and self.name_rect.collidepoint(pg.mouse.get_pos()) and not App.modal_info:
            refresh_modal_text_boxes()
            App.left_clicked = False
            App.modal_info = [pg.rect.Rect(scale_pos(600, 375), scale_pos(400, 150)), self]
            App.text_boxes.append(TextBox("Enter Name", scale_pos(650, 473), scale_pos(115, 42), 12, None, self.name))
            App.text_boxes.append(TextBox("Enter Name", scale_pos(835, 473), scale_pos(115, 42), 10, None, self.pronoun))

class Player:
    def __init__(self, center_pos, seat_num, token):
        self.name = ""
        self.pronoun = ""
        self.image = None
        self.token = token
        self.size = scale_pos(93, 93)
        self.seat_num = seat_num
        self.rect = pg.rect.Rect((center_pos[0] - self.size [0] // 2, center_pos[1] - self.size[1] // 2), self.size)
        self.name_rect = pg.rect.Rect((0, 0), scale_pos(115, 42))
        if self.rect.centery > round(450 * App.window_scale):
            self.name_rect.midtop = self.rect.midbottom
        else:
            self.name_rect.midbottom = self.rect.midtop

    def update(self):
        angle = ((self.seat_num - 1) / len(App.seats)) * 2 * math.pi - (math.pi / 2)
        player_x = round(800 * App.window_scale) + math.cos(angle) * round(353 * App.window_scale)
        player_y = round(450 * App.window_scale) + math.sin(angle) * round(353 * App.window_scale)
        self.size = scale_pos(93, 93)
        self.rect = pg.rect.Rect((player_x - self.size[0] // 2, player_y - self.size[1] // 2), self.size)
        self.name_rect = pg.rect.Rect((0, 0), scale_pos(115, 42))
        if self.rect.centery > round(450 * App.window_scale):
            self.name_rect.midtop = self.rect.midbottom
        else:
            self.name_rect.midbottom = self.rect.midtop
        if self.image:
            self.image = pg.transform.smoothscale(NAME_IMAGE[self.name], (round(93 * App.window_scale) - 6, round(93 * App.window_scale) - 6))

    def draw(self):
        # Draw Player Image, Background, and Border
        pg.draw.rect(App.window, App.dark_background, self.rect, border_radius=5)
        player_image = copy.copy(self.image)
        if self.image:
            if self.token.dead_state != DeadState.ALIVE:
                player_image = pg.transform.grayscale(player_image)
            App.window.blit(player_image, (self.rect.left + 3, self.rect.top + 3))
        pg.draw.rect(App.window, App.accent, self.rect, 3, 5)

    def draw_name(self):
        # Draw Nameplate Background and Border
        pg.draw.rect(App.window, App.dark_background, self.name_rect, border_radius=5)
        pg.draw.rect(App.window, App.accent, self.name_rect, 3, 5)
        # Draw Name and Pronoun Text
        display_text([self.name], (self.name_rect.centerx, self.name_rect.top + 10), 12, Anchor.TOP_MIDDLE)
        display_text([self.pronoun], (self.name_rect.centerx, self.name_rect.bottom - 10), 10, Anchor.BOTTOM_MIDDLE)
        # Check if the Nameplate has been Clicked
        if App.left_clicked and self.name_rect.collidepoint(pg.mouse.get_pos()) and not App.modal_info:
            refresh_modal_text_boxes()
            App.left_clicked = False
            App.modal_info = [pg.rect.Rect(scale_pos(600, 375), scale_pos(400, 150)), self]
            App.text_boxes.append(TextBox("Enter Name", scale_pos(650, 473), scale_pos(115, 42), 12, start_input=self.name))
            App.text_boxes.append(TextBox("Enter Name", scale_pos(835, 473), scale_pos(115, 42), 10, start_input=self.pronoun))