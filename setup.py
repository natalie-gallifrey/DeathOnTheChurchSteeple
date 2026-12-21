import pygame as pg
import pygame.freetype
from enum import Enum
import os
import math
from character import Character, Alignment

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
NICKY = pg.image.load(os.path.join("Player Images", "Nicky.png"))
PICE = pg.image.load(os.path.join("Player Images", "Pice.png"))
RYAN = pg.image.load(os.path.join("Player Images", "Ryan.png"))
HANNAH = pg.image.load(os.path.join("Player Images", "Hannah.png"))
KYRA = pg.image.load(os.path.join("Player Images", "Kyra.png"))

NAME_IMAGE = {
    "Natalie Gallifrey": NATALIE_GALLIFREY,
    "Ben Burns": BEN_BURNS,
    "Nicky": NICKY,
    "Pice": PICE,
    "TheMavRyan": RYAN,
    "Hannah": HANNAH,
    "Kyra": KYRA
}

# Characters
STEWARD = Character("steward", "Steward", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "steward_good.png")),
                    pg.image.load(os.path.join("Character Images", "steward_evil.png")), ["Know"])
KNIGHT = Character("knight", "Knight", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "knight_good.png")),
                    pg.image.load(os.path.join("Character Images", "knight_evil.png")), ["Know"])
CHEF = Character("chef", "Chef", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "chef_good.png")),
                    pg.image.load(os.path.join("Character Images", "chef_evil.png")))
NOBLE = Character("noble", "Noble", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "noble_good.png")),
                    pg.image.load(os.path.join("Character Images", "noble_evil.png")), ["Know"])
INVESTIGATOR = Character("investigator", "Investigator", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "investigator_good.png")),
                    pg.image.load(os.path.join("Character Images", "investigator_evil.png")), ["Minion", "Wrong"])
WASHERWOMAN = Character("washerwoman", "Washerwoman", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "washerwoman_good.png")),
                    pg.image.load(os.path.join("Character Images", "washerwoman_evil.png")), ["Townsfolk", "Wrong"])
CLOCKMAKER = Character("clockmaker", "Clockmaker", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "clockmaker_good.png")),
                    pg.image.load(os.path.join("Character Images", "clockmaker_evil.png")))
GRANDMOTHER = Character("grandmother", "Grandmother", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "grandmother_good.png")),
                    pg.image.load(os.path.join("Character Images", "grandmother_evil.png")), ["Grandchild", "Dead"])
LIBRARIAN = Character("librarian", "Librarian", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "librarian_good.png")),
                    pg.image.load(os.path.join("Character Images", "librarian_evil.png")), ["Outsider", "Wrong"])
SHUGENJA = Character("shugenja", "Shugenja", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "shugenja_good.png")),
                    pg.image.load(os.path.join("Character Images", "shugenja_evil.png")))
PIXIE = Character("pixie", "Pixie", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "pixie_good.png")),
                    pg.image.load(os.path.join("Character Images", "pixie_evil.png")), ["Mad", "Has Ability"])
BOUNTY_HUNTER = Character("bountyhunter", "Bounty Hunter", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "bountyhunter_good.png")),
                    pg.image.load(os.path.join("Character Images", "bountyhunter_evil.png")), ["Know"])
EMPATH = Character("empath", "Empath", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "empath_good.png")),
                    pg.image.load(os.path.join("Character Images", "empath_evil.png")))
HIGH_PRIESTESS = Character("highpriestess", "High Priestess", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "highpriestess_good.png")),
                    pg.image.load(os.path.join("Character Images", "highpriestess_evil.png")))
SAILOR = Character("sailor", "Sailor", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "sailor_good.png")),
                    pg.image.load(os.path.join("Character Images", "sailor_evil.png")), ["Drunk"])
BALLOONIST = Character("balloonist", "Balloonist", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "balloonist_good.png")),
                    pg.image.load(os.path.join("Character Images", "balloonist_evil.png")), ["Know"])
GENERAL = Character("general", "General", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "general_good.png")),
                    pg.image.load(os.path.join("Character Images", "general_evil.png")))
PREACHER = Character("preacher", "Preacher", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "preacher_good.png")),
                    pg.image.load(os.path.join("Character Images", "preacher_evil.png")), ["No Ability"])
CHAMBERMAID = Character("chambermaid", "Chambermaid", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "chambermaid_good.png")),
                    pg.image.load(os.path.join("Character Images", "chambermaid_evil.png")))
VILLAGEIDIOT = Character("villageidiot", "Village Idiot", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "villageidiot_good.png")),
                    pg.image.load(os.path.join("Character Images", "villageidiot_evil.png")), ["Drunk"])
SNAKECHARMER = Character("snakecharmer", "Snake Charmer", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "snakecharmer_good.png")),
                    pg.image.load(os.path.join("Character Images", "snakecharmer_evil.png")), ["Poisoned"])
MATHEMATICIAN = Character("mathematician", "Mathematician", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "mathematician_good.png")),
                    pg.image.load(os.path.join("Character Images", "mathematician_evil.png")), ["Abnormal"])
KING = Character("king", "King", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "king_good.png")),
                    pg.image.load(os.path.join("Character Images", "king_evil.png")))
DREAMER = Character("dreamer", "Dreamer", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "dreamer_good.png")),
                    pg.image.load(os.path.join("Character Images", "dreamer_evil.png")))
FORTUNETELLER = Character("fortuneteller", "Fortune Teller", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "fortuneteller_good.png")),
                    pg.image.load(os.path.join("Character Images", "fortuneteller_evil.png")), ["Red Herring"])
CULTLEADER = Character("cultleader", "Cult Leader", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "cultleader_good.png")),
                    pg.image.load(os.path.join("Character Images", "cultleader_evil.png")))
FLOWERGIRL = Character("flowergirl", "Flowergirl", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "flowergirl_good.png")),
                    pg.image.load(os.path.join("Character Images", "flowergirl_evil.png")), ["Demon Voted"])
TOWNCRIER = Character("towncrier", "Town Crier", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "towncrier_good.png")),
                    pg.image.load(os.path.join("Character Images", "towncrier_evil.png")), ["Minion Nominated"])
ORACLE = Character("oracle", "Oracle", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "oracle_good.png")),
                    pg.image.load(os.path.join("Character Images", "oracle_evil.png")))
UNDERTAKER = Character("undertaker", "Undertaker", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "undertaker_good.png")),
                    pg.image.load(os.path.join("Character Images", "undertaker_evil.png")), ["Died Today"])
INNKEEPER = Character("innkeeper", "Innkeeper", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "innkeeper_good.png")),
                    pg.image.load(os.path.join("Character Images", "innkeeper_evil.png")), ["Safe", "Drunk"])
MONK = Character("monk", "Monk", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "monk_good.png")),
                    pg.image.load(os.path.join("Character Images", "monk_evil.png")), ["Safe"])
GAMBLER = Character("gambler", "Gambler", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "gambler_good.png")),
                    pg.image.load(os.path.join("Character Images", "gambler_evil.png")), ["Dead"])
ACROBAT = Character("acrobat", "Acrobat", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "acrobat_good.png")),
                    pg.image.load(os.path.join("Character Images", "acrobat_evil.png")), ["Dead", "Chosen"])
EXORCIST = Character("exorcist", "Exorcist", Alignment.GOOD,
                    pg.image.load(os.path.join("Character Images", "exorcist_good.png")),
                    pg.image.load(os.path.join("Character Images", "exorcist_evil.png")), ["Chosen"])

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
    storytellers = []
    st_friends = []
    st_reminders = []
    st_bluffs = []
    modal_info = []
    characters = [STEWARD, KNIGHT, CHEF, NOBLE, INVESTIGATOR, WASHERWOMAN, CLOCKMAKER, GRANDMOTHER, LIBRARIAN, SHUGENJA, PIXIE, BOUNTY_HUNTER, EMPATH, HIGH_PRIESTESS,
                  SAILOR, BALLOONIST, GENERAL, PREACHER, CHAMBERMAID, VILLAGEIDIOT, SNAKECHARMER, MATHEMATICIAN, KING, DREAMER, FORTUNETELLER, CULTLEADER,
                  FLOWERGIRL, TOWNCRIER, ORACLE, UNDERTAKER, INNKEEPER, MONK, GAMBLER, ACROBAT, EXORCIST]
    # Input
    text_boxes = []
    pressed_enter = False
    left_clicked = False
    right_clicked = False
    # Colours
    light_background = "#000069"
    dark_background = "#000042"
    text_colour = "#FF5500"
    accent = "#D5006D"
    selected = "#005500"
    # Networking
    host_ip = None

# Utility Functions:

def display_text(lines, position, font_size = 50, anchor = Anchor.TOP_LEFT, colour = App.text_colour, shrink_fit = False):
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

def refresh_modal_text_boxes():
    App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
    App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Search Character"]

ALLOWED_INPUTS = [pg.K_0, pg.K_1, pg.K_2, pg.K_3, pg.K_4, pg.K_5, pg.K_6, pg.K_7, pg.K_8, pg.K_9, pg.K_a, pg.K_b, pg.K_c, pg.K_d, pg.K_e, pg.K_f, pg.K_g, pg.K_h,
                  pg.K_i, pg.K_j, pg.K_k, pg.K_l, pg.K_m, pg.K_n, pg.K_o, pg.K_p, pg.K_q, pg.K_r, pg.K_s, pg.K_t, pg.K_u, pg.K_v, pg.K_w, pg.K_x, pg.K_y, pg.K_z, pg.K_SPACE,
                  pg.K_EXCLAIM, pg.K_QUESTION, pg.K_AMPERSAND, pg.K_ASTERISK, pg.K_AT, pg.K_PERCENT, pg.K_COMMA, pg.K_EQUALS, pg.K_GREATER, pg.K_LESS, pg.K_HASH, pg.K_LEFTPAREN,
                  pg.K_RIGHTPAREN, pg.K_COLON, pg.K_QUOTE, pg.K_SEMICOLON]