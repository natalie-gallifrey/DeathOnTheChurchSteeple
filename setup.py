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
    # Colours
    dark_background = "#000042"
    light_background = "#000069"
    text_colour = "#FF5500"
    accent = "#D5006D"