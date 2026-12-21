import pygame as pg
import pygame.freetype
from enum import Enum
import os
import math

pg.init()
pg.display.set_caption("Death On The Church Steeple")
MONITOR_WIDTH = pg.display.Info().current_w
MONITOR_HEIGHT = pg.display.Info().current_h
CLOCK = pg.time.Clock()
DEBUG = True
GAME_FONT = pg.freetype.Font(os.path.join("game_font.ttf"))

# Player Images
NATALIE_GALLIFREY = pg.image.load(os.path.join("Player Images", "Natalie Gallifrey.png"))
BEN_BURNS = pg.image.load(os.path.join("Player Images", "Ben B.png"))

NAME_IMAGE = {
    "Natalie Gallifrey": NATALIE_GALLIFREY,
    "Ben Burns": BEN_BURNS
}

class Anchor(Enum):
    TOP_LEFT = 0
    TOP_MIDDLE = 1
    TOP_RIGHT = 2
    MIDDLE_LEFT = 3
    CENTER = 4
    MIDDLE_RIGHT = 5
    BOTTOM_LEFT = 6
    BOTTOM_MIDDLE = 7
    BOTTOM_RIGHT = 8

class App:
    fullscreen = False
    width, height = 1600, 900
    window = pg.display.set_mode((width, height))
    window_scale = 1.0
    prev_scale = 1.0 # The Previous Scale of the Window
    seats = [] # Seat Data
    st_rects = []
    st_nameplate = ["", "", None]
    st_token = None
    st_friends = []
    st_reminders = []
    st_bluffs = []
    modal_info = []
    # Input
    text_boxes = []
    pressed_enter = False
    left_clicked = False
    # Colours
    light_background = "#000069"
    dark_background = "#000042"
    text_colour = "#FF5500"
    accent = "#D5006D"
    selected = "#005500"
    # Networking
    host_ip = None

# Utility Functions:

def display_text(lines, position, font_size = 50, anchor = Anchor.TOP_LEFT, colour = App.text_colour):
    y = 0
    for i in range(len(lines)):
        line = lines[i]
        line_rect = GAME_FONT.get_rect(line, size=int(font_size*App.height/900))
        match anchor:
            case Anchor.TOP_MIDDLE:
                GAME_FONT.render_to(App.window, (position[0] - round(line_rect.width / 2), position[1] + y), line, colour, size=int(font_size*App.height/900))
                y += line_rect.height + 5
            case Anchor.TOP_LEFT:
                GAME_FONT.render_to(App.window, (position[0], position[1] + y), line, colour, size=int(font_size * App.height / 900))
                y += line_rect.height + 5
            case Anchor.MIDDLE_LEFT:
                GAME_FONT.render_to(App.window, (position[0], (position[1] - round(line_rect.height / 2)) + y), line, colour, size=int(font_size * App.height / 900))
                y += line_rect.height + 5
            case Anchor.CENTER:
                GAME_FONT.render_to(App.window, (position[0] - round(line_rect.width / 2), (position[1] - round(line_rect.height / 2)) + y), line, colour,
                                    size=int(font_size * App.height / 900))
                y += line_rect.height + 5
            case Anchor.BOTTOM_MIDDLE:
                GAME_FONT.render_to(App.window,
                                    (position[0] - round(line_rect.width / 2), (position[1] - line_rect.height) + y), line, colour, size=int(font_size * App.height / 900))
                y += line_rect.height + 5

def scale_pos(pos_0, pos_1):
    return round(pos_0 * App.window_scale), round(pos_1 * App.window_scale)

def scale_tuple(pos):
    return round(pos[0] * App.window_scale), round(pos[1] * App.window_scale)

ALLOWED_INPUTS = [pg.K_0, pg.K_1, pg.K_2, pg.K_3, pg.K_4, pg.K_5, pg.K_6, pg.K_7, pg.K_8, pg.K_9, pg.K_a, pg.K_b, pg.K_c, pg.K_d, pg.K_e, pg.K_f, pg.K_g, pg.K_h,
                  pg.K_i, pg.K_j, pg.K_k, pg.K_l, pg.K_m, pg.K_n, pg.K_o, pg.K_p, pg.K_q, pg.K_r, pg.K_s, pg.K_t, pg.K_u, pg.K_v, pg.K_w, pg.K_x, pg.K_y, pg.K_z, pg.K_SPACE,
                  pg.K_EXCLAIM, pg.K_QUESTION, pg.K_AMPERSAND, pg.K_ASTERISK, pg.K_AT, pg.K_PERCENT, pg.K_COMMA, pg.K_EQUALS, pg.K_GREATER, pg.K_LESS, pg.K_HASH, pg.K_LEFTPAREN,
                  pg.K_RIGHTPAREN, pg.K_COLON, pg.K_QUOTE, pg.K_SEMICOLON]