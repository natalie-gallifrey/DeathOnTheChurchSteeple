import pygame as pg
import pygame.freetype
from enum import Enum
import os

pg.init()
pg.display.set_caption("Death On The Church Steeple")
MONITOR_WIDTH = pg.display.Info().current_w
MONITOR_HEIGHT = pg.display.Info().current_h
CLOCK = pg.time.Clock()
DEBUG = True
GAME_FONT = pg.freetype.Font(os.path.join("game_font.ttf"))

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
    # Input
    text_boxes = []
    pressed_enter = False
    left_clicked = False
    # Colours
    dark_background = "#000042"
    light_background = "#000069"
    text_colour = "#FF5500"
    accent = "#D5006D"
    selected = "#005500"
    # Networking
    host_ip = None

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

def scale_pos(pos_0, pos_1):
    return round(pos_0 * App.window_scale), round(pos_1 * App.window_scale)