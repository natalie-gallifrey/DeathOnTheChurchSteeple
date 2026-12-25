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
LYCANTHROPE = Character("lycanthrope", "Lycanthrope", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "lycanthrope_good.png")), pg.image.load(os.path.join("Character Images", "lycanthrope_evil.png")))
GOSSIP = Character("gossip", "Gossip", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "gossip_good.png")), pg.image.load(os.path.join("Character Images", "gossip_evil.png")))
SAVANT = Character("savant", "Savant", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "savant_good.png")), pg.image.load(os.path.join("Character Images", "savant_evil.png")))
ALSAAHIR = Character("alsaahir", "Alsaahir", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "alsaahir_good.png")), pg.image.load(os.path.join("Character Images", "alsaahir_evil.png")))
ENGINEER = Character("engineer", "Engineer", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "engineer_good.png")), pg.image.load(os.path.join("Character Images", "engineer_evil.png")))
NIGHTWATCHMAN = Character("nightwatchman", "Nightwatchman", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "nightwatchman_good.png")), pg.image.load(os.path.join("Character Images", "nightwatchman_evil.png")))
COURTIER = Character("courtier", "Courtier", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "courtier_good.png")), pg.image.load(os.path.join("Character Images", "courtier_evil.png")))
SEAMSTRESS = Character("seamstress", "Seamstress", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "seamstress_good.png")), pg.image.load(os.path.join("Character Images", "seamstress_evil.png")))
PHILOSOPHER = Character("philosopher", "Philosopher", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "philosopher_good.png")), pg.image.load(os.path.join("Character Images", "philosopher_evil.png")))
HUNTSMAN = Character("huntsman", "Huntsman", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "huntsman_good.png")), pg.image.load(os.path.join("Character Images", "huntsman_evil.png")))
PROFESSOR = Character("professor", "Professor", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "professor_good.png")), pg.image.load(os.path.join("Character Images", "professor_evil.png")))
ARTIST = Character("artist", "Artist", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "artist_good.png")), pg.image.load(os.path.join("Character Images", "artist_evil.png")))
SLAYER = Character("slayer", "Slayer", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "slayer_good.png")), pg.image.load(os.path.join("Character Images", "slayer_evil.png")))
FISHERMAN = Character("fisherman", "Fisherman", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "fisherman_good.png")), pg.image.load(os.path.join("Character Images", "fisherman_evil.png")))
PRINCESS = Character("princess", "Princess", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "princess_good.png")), pg.image.load(os.path.join("Character Images", "princess_evil.png")))
JUGGLER = Character("juggler", "Juggler", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "juggler_good.png")), pg.image.load(os.path.join("Character Images", "juggler_evil.png")))
SOLDIER = Character("soldier", "Soldier", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "soldier_good.png")), pg.image.load(os.path.join("Character Images", "soldier_evil.png")))
ALCHEMIST = Character("alchemist", "Alchemist", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "alchemist_good.png")), pg.image.load(os.path.join("Character Images", "alchemist_evil.png")))
CANNIBAL = Character("cannibal", "Cannibal", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "cannibal_good.png")), pg.image.load(os.path.join("Character Images", "cannibal_evil.png")))
AMNESIAC = Character("amnesiac", "Amnesiac", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "amnesiac_good.png")), pg.image.load(os.path.join("Character Images", "amnesiac_evil.png")))
FARMER = Character("farmer", "Farmer", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "farmer_good.png")), pg.image.load(os.path.join("Character Images", "farmer_evil.png")))
MINSTREL = Character("minstrel", "Minstrel", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "minstrel_good.png")), pg.image.load(os.path.join("Character Images", "minstrel_evil.png")))
RAVENKEEPER = Character("ravenkeeper", "Ravenkeeper", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "ravenkeeper_good.png")), pg.image.load(os.path.join("Character Images", "ravenkeeper_evil.png")))
SAGE = Character("sage", "Sage", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "sage_good.png")), pg.image.load(os.path.join("Character Images", "sage_evil.png")))
CHOIRBOY = Character("choirboy", "Choirboy", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "choirboy_good.png")), pg.image.load(os.path.join("Character Images", "choirboy_evil.png")))
BANSHEE = Character("banshee", "Banshee", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "banshee_good.png")), pg.image.load(os.path.join("Character Images", "banshee_evil.png")))
TEALADY = Character("tealady", "Tealady", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "tealady_good.png")), pg.image.load(os.path.join("Character Images", "tealady_evil.png")))
MAYOR = Character("mayor", "Mayor", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "mayor_good.png")), pg.image.load(os.path.join("Character Images", "mayor_evil.png")))
FOOL = Character("fool", "Fool", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "fool_good.png")), pg.image.load(os.path.join("Character Images", "fool_evil.png")))
VIRGIN = Character("virgin", "Virgin", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "virgin_good.png")), pg.image.load(os.path.join("Character Images", "virgin_evil.png")))
MAGICIAN = Character("magician", "Magician", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "magician_good.png")), pg.image.load(os.path.join("Character Images", "magician_evil.png")))
POPPYGROWER = Character("poppygrower", "Poppygrower", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "poppygrower_good.png")), pg.image.load(os.path.join("Character Images", "poppygrower_evil.png")))
PACIFIST = Character("pacifist", "Pacifist", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "pacifist_good.png")), pg.image.load(os.path.join("Character Images", "pacifist_evil.png")))
ATHEIST = Character("atheist", "Atheist", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "atheist_good.png")), pg.image.load(os.path.join("Character Images", "atheist_evil.png")))
HERMIT = Character("hermit", "Hermit", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "hermit_good.png")), pg.image.load(os.path.join("Character Images", "hermit_evil.png")))
BUTLER = Character("butler", "Butler", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "butler_good.png")), pg.image.load(os.path.join("Character Images", "butler_evil.png")))
GOON = Character("goon", "Goon", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "goon_good.png")), pg.image.load(os.path.join("Character Images", "goon_evil.png")))
OGRE = Character("ogre", "Ogre", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "ogre_good.png")), pg.image.load(os.path.join("Character Images", "ogre_evil.png")))
LUNATIC = Character("lunatic", "Lunatic", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "lunatic_good.png")), pg.image.load(os.path.join("Character Images", "lunatic_evil.png")))
DRUNK = Character("drunk", "Drunk", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "drunk_good.png")), pg.image.load(os.path.join("Character Images", "drunk_evil.png")))
TINKER = Character("tinker", "Tinker", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "tinker_good.png")), pg.image.load(os.path.join("Character Images", "tinker_evil.png")))
RECLUSE = Character("recluse", "Recluse", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "recluse_good.png")), pg.image.load(os.path.join("Character Images", "recluse_evil.png")))
GOLEM = Character("golem", "Golem", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "golem_good.png")), pg.image.load(os.path.join("Character Images", "golem_evil.png")))
SWEETHEART = Character("sweetheart", "Sweetheart", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "sweetheart_good.png")), pg.image.load(os.path.join("Character Images", "sweetheart_evil.png")))
PLAGUEDOCTOR = Character("plaguedoctor", "Plague Doctor", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "plaguedoctor_good.png")), pg.image.load(os.path.join("Character Images", "plaguedoctor_evil.png")))
KLUTZ = Character("klutz", "Klutz", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "klutz_good.png")), pg.image.load(os.path.join("Character Images", "klutz_evil.png")))
MOONCHILD = Character("moonchild", "Moonchild", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "moonchild_good.png")), pg.image.load(os.path.join("Character Images", "moonchild_evil.png")))
SAINT = Character("saint", "Saint", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "saint_good.png")), pg.image.load(os.path.join("Character Images", "saint_evil.png")))
BARBER = Character("barber", "Barber", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "barber_good.png")), pg.image.load(os.path.join("Character Images", "barber_evil.png")))
HATTER = Character("hatter", "Hatter", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "hatter_good.png")), pg.image.load(os.path.join("Character Images", "hatter_evil.png")))
MUTANT = Character("mutant", "Mutant", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "mutant_good.png")), pg.image.load(os.path.join("Character Images", "mutant_evil.png")))
POLITICIAN = Character("politician", "Politician", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "politician_good.png")), pg.image.load(os.path.join("Character Images", "politician_evil.png")))
ZEALOT = Character("zealot", "Zealot", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "zealot_good.png")), pg.image.load(os.path.join("Character Images", "zealot_evil.png")))
DAMSEL = Character("damsel", "Damsel", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "damsel_good.png")), pg.image.load(os.path.join("Character Images", "damsel_evil.png")))
SNITCH = Character("snitch", "Snitch", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "snitch_good.png")), pg.image.load(os.path.join("Character Images", "snitch_evil.png")))
HERETIC = Character("heretic", "Heretic", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "heretic_good.png")), pg.image.load(os.path.join("Character Images", "heretic_evil.png")))
PUZZLEMASTER = Character("puzzlemaster", "Puzzlemaster", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "puzzlemaster_good.png")), pg.image.load(os.path.join("Character Images", "puzzlemaster_evil.png")))
MEZEPHELES = Character("mezepheles", "Mezepheles", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "mezepheles_good.png")), pg.image.load(os.path.join("Character Images", "mezepheles_evil.png")))
GODFATHER = Character("godfather", "Godfather", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "godfather_good.png")), pg.image.load(os.path.join("Character Images", "godfather_evil.png")))
POISONER = Character("poisoner", "Poisoner", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "poisoner_good.png")), pg.image.load(os.path.join("Character Images", "poisoner_evil.png")))
DEVILSADVOCATE = Character("devilsadvocate", "Devil's Advocate", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "devilsadvocate_good.png")), pg.image.load(os.path.join("Character Images", "devilsadvocate_evil.png")))
SPY = Character("spy", "Spy", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "spy_good.png")), pg.image.load(os.path.join("Character Images", "spy_evil.png")))
HARPY = Character("harpy", "Harpy", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "harpy_good.png")), pg.image.load(os.path.join("Character Images", "harpy_evil.png")))
WITCH = Character("witch", "Witch", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "witch_good.png")), pg.image.load(os.path.join("Character Images", "witch_evil.png")))
CERENOVUS = Character("cerenovus", "Cerenovus", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "cerenovus_good.png")), pg.image.load(os.path.join("Character Images", "cerenovus_evil.png")))
FEARMONGER = Character("fearmonger", "Fearmonger", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "fearmonger_good.png")), pg.image.load(os.path.join("Character Images", "fearmonger_evil.png")))
PITHAG = Character("pithag", "Pit-Hag", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "pithag_good.png")), pg.image.load(os.path.join("Character Images", "pithag_evil.png")))
PSYCHOPATH = Character("psychopath", "Psychopath", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "psychopath_good.png")), pg.image.load(os.path.join("Character Images", "psychopath_evil.png")))
ASSASSIN = Character("assassin", "Assassin", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "assassin_good.png")), pg.image.load(os.path.join("Character Images", "assassin_evil.png")))
WIZARD = Character("wizard", "Wizard", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "wizard_good.png")), pg.image.load(os.path.join("Character Images", "wizard_evil.png")))
XAAN = Character("xaan", "Xaan", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "xaan_good.png")), pg.image.load(os.path.join("Character Images", "xaan_evil.png")))
MARIONETTE = Character("marionette", "Marionette", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "marionette_good.png")), pg.image.load(os.path.join("Character Images", "marionette_evil.png")))
WRAITH = Character("wraith", "Wraith", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "wraith_good.png")), pg.image.load(os.path.join("Character Images", "wraith_evil.png")))
SUMMONER = Character("summoner", "Summoner", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "summoner_good.png")), pg.image.load(os.path.join("Character Images", "summoner_evil.png")))
EVILTWIN = Character("eviltwin", "Evil Twin", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "eviltwin_good.png")), pg.image.load(os.path.join("Character Images", "eviltwin_evil.png")))
GOBLIN = Character("goblin", "Goblin", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "goblin_good.png")), pg.image.load(os.path.join("Character Images", "goblin_evil.png")))
BOOMDANDY = Character("boomdandy", "Boomdandy", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "boomdandy_good.png")), pg.image.load(os.path.join("Character Images", "boomdandy_evil.png")))
MASTERMIND = Character("mastermind", "Mastermind", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "mastermind_good.png")), pg.image.load(os.path.join("Character Images", "mastermind_evil.png")))
SCARLETWOMAN = Character("scarletwoman", "Scarlet Woman", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "scarletwoman_good.png")), pg.image.load(os.path.join("Character Images", "scarletwoman_evil.png")))
VIZIER = Character("vizier", "Vizier", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "vizier_good.png")), pg.image.load(os.path.join("Character Images", "vizier_evil.png")))
ORGANGRINDER = Character("organgrinder", "Organ Grinder", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "organgrinder_good.png")), pg.image.load(os.path.join("Character Images", "organgrinder_evil.png")))
BOFFIN = Character("boffin", "Boffin", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "boffin_good.png")), pg.image.load(os.path.join("Character Images", "boffin_evil.png")))
BARON = Character("baron", "Baron", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "baron_good.png")), pg.image.load(os.path.join("Character Images", "baron_evil.png")))
YAGGABABBLE = Character("yaggababble", "Yaggababble", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "yaggababble_good.png")), pg.image.load(os.path.join("Character Images", "yaggababble_evil.png")))
PUKKA = Character("pukka", "Pukka", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "pukka_good.png")), pg.image.load(os.path.join("Character Images", "pukka_evil.png")))
LILMONSTA = Character("lilmonsta", "Lil' Monsta", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "lilmonsta_good.png")), pg.image.load(os.path.join("Character Images", "lilmonsta_evil.png")))
NODASHII = Character("nodashii", "No Dashii", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "nodashii_good.png")), pg.image.load(os.path.join("Character Images", "nodashii_evil.png")))
IMP = Character("imp", "Imp", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "imp_good.png")), pg.image.load(os.path.join("Character Images", "imp_evil.png")))
SHABALOTH = Character("shabaloth", "Shabaloth", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "shabaloth_good.png")), pg.image.load(os.path.join("Character Images", "shabaloth_evil.png")))
OJO = Character("ojo", "Ojo", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "ojo_good.png")), pg.image.load(os.path.join("Character Images", "ojo_evil.png")))
KAZALI = Character("kazali", "Kazali", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "kazali_good.png")), pg.image.load(os.path.join("Character Images", "kazali_evil.png")))
PO = Character("po", "Po", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "po_good.png")), pg.image.load(os.path.join("Character Images", "po_evil.png")))
ZOMBUUL = Character("zombuul", "Zombuul", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "zombuul_good.png")), pg.image.load(os.path.join("Character Images", "zombuul_evil.png")))
VIGORMORTIS = Character("vigormortis", "Vigormortis", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "vigormortis_good.png")), pg.image.load(os.path.join("Character Images", "vigormortis_evil.png")))
VORTOX = Character("vortox", "Vortox", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "vortox_good.png")), pg.image.load(os.path.join("Character Images", "vortox_evil.png")))
LEGION = Character("legion", "Legion", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "legion_good.png")), pg.image.load(os.path.join("Character Images", "legion_evil.png")))
FANGGU = Character("fanggu", "Fanggu", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "fanggu_good.png")), pg.image.load(os.path.join("Character Images", "fanggu_evil.png")))
LORDOFTYPHON = Character("lordoftyphon", "Lord of Typhon", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "lordoftyphon_good.png")), pg.image.load(os.path.join("Character Images", "lordoftyphon_evil.png")))
LLEECH = Character("lleech", "Lleech", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "lleech_good.png")), pg.image.load(os.path.join("Character Images", "lleech_evil.png")))
ALHADIKHIA = Character("alhadikhia", "Al-Hadikhia", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "alhadikhia_good.png")), pg.image.load(os.path.join("Character Images", "alhadikhia_evil.png")))
RIOT = Character("riot", "Riot", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "riot_good.png")), pg.image.load(os.path.join("Character Images", "riot_evil.png")))
LEVIATHAN = Character("leviathan", "Leviathan", Alignment.EVIL, pg.image.load(os.path.join("Character Images", "leviathan_good.png")), pg.image.load(os.path.join("Character Images", "leviathan_evil.png")))
THIEF = Character("thief", "Thief", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "thief_good.png")), pg.image.load(os.path.join("Character Images", "thief_evil.png")))
BUREAUCRAT = Character("bureaucrat", "Bureaucrat", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "bureaucrat_good.png")), pg.image.load(os.path.join("Character Images", "bureaucrat_evil.png")))
BARISTA = Character("barista", "Barista", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "barista_good.png")), pg.image.load(os.path.join("Character Images", "barista_evil.png")))
HARLOT = Character("harlot", "Harlot", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "harlot_good.png")), pg.image.load(os.path.join("Character Images", "harlot_evil.png")))
BUTCHER = Character("butcher", "Butcher", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "butcher_good.png")), pg.image.load(os.path.join("Character Images", "butcher_evil.png")))
CACKLEJACK = Character("cacklejack", "Cacklejack", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "cacklejack_good.png")), pg.image.load(os.path.join("Character Images", "cacklejack_evil.png")))
GUNSLINGER = Character("gunslinger", "Gunslinger", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "gunslinger_good.png")), pg.image.load(os.path.join("Character Images", "gunslinger_evil.png")))
MATRON = Character("matron", "Matron", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "matron_good.png")), pg.image.load(os.path.join("Character Images", "matron_evil.png")))
GANGSTER = Character("gangster", "Gangster", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "gangster_good.png")), pg.image.load(os.path.join("Character Images", "gangster_evil.png")))
BONECOLLECTOR = Character("bonecollector", "Bone Collector", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "bonecollector_good.png")), pg.image.load(os.path.join("Character Images", "bonecollector_evil.png")))
JUDGE = Character("judge", "Judge", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "judge_good.png")), pg.image.load(os.path.join("Character Images", "judge_evil.png")))
APPRENTICE = Character("apprentice", "Apprentice", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "apprentice_good.png")), pg.image.load(os.path.join("Character Images", "apprentice_evil.png")))
BEGGAR = Character("beggar", "Beggar", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "beggar_good.png")), pg.image.load(os.path.join("Character Images", "beggar_evil.png")))
DEVIANT = Character("deviant", "Deviant", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "deviant_good.png")), pg.image.load(os.path.join("Character Images", "deviant_evil.png")))
SCAPEGOAT = Character("scapegoat", "Scapegoat", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "scapegoat_good.png")), pg.image.load(os.path.join("Character Images", "scapegoat_evil.png")))
GNOME = Character("gnome", "Gnome", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "gnome_good.png")), pg.image.load(os.path.join("Character Images", "gnome_evil.png")))
BISHOP = Character("bishop", "Bishop", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "bishop_good.png")), pg.image.load(os.path.join("Character Images", "bishop_evil.png")))
VOUDON = Character("voudon", "Voudon", Alignment.GOOD, pg.image.load(os.path.join("Character Images", "voudon_good.png")), pg.image.load(os.path.join("Character Images", "voudon_evil.png")))

ANGEL = Character("angel", "Angel", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "angel.png")))
BUDDHIST = Character("buddhist", "Buddhist", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "buddhist.png")))
DEUSEXFIASCO = Character("deusexfiasco", "Deus ex Fiasco", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "deusexfiasco.png")))
DOOMSAYER = Character("doomsayer", "Doomsayer", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "doomsayer.png")))
DUCHESS = Character("duchess", "Duchess", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "duchess.png")))
FERRYMAN = Character("ferryman", "Ferryman", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "ferryman.png")))
FIBBIN = Character("fibbin", "Fibbin", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "fibbin.png")))
FIDDLER = Character("fiddler", "Fiddler", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "fiddler.png")))
HELLSLIBRARIAN = Character("hellslibrarian", "Hell's Librarian", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "hellslibrarian.png")))
REVOLUTIONARY = Character("revolutionary", "Revolutionary", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "revolutionary.png")))
SENTINEL = Character("sentinel", "Sentinel", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "sentinel.png")))
SPIRITOFIVORY = Character("spiritofivory", "Spirit of Ivory", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "spiritofivory.png")))
TOYMAKER = Character("toymaker", "Toymaker", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "toymaker.png")))
BIGWIG = Character("bigwig", "Big Wig", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "bigwig.png")))
BOOTLEGGER = Character("bootlegger", "Bootlegger", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "bootlegger.png")))
GARDENER = Character("gardener", "Gardener", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "gardener.png")))
GODOFUG = Character("godofug", "God of Ug", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "godofug.png")))
HINDU = Character("hindu", "Hindu", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "hindu.png")))
KNAVES = Character("knaves", "Knaves", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "knaves.png")))
POPE = Character("pope", "Pope", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "pope.png")))
STORMCATCHER = Character("stormcatcher", "Storm Catcher", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "stormcatcher.png")))
TOR = Character("tor", "Tor", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "tor.png")))
VENTRILOQUIST = Character("ventriloquist", "Ventriloquist", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "ventriloquist.png")))
ZENOMANCER = Character("zenomancer", "Zenomancer", Alignment.GOOD, pg.image.load(os.path.join("NPC Images", "zenomancer.png")))

standard_amy_order = ["thief", "bureaucrat", "barista", "harlot", "butcher", "cacklejack", "gunslinger", "matron", "gangster", "bonecollector", "judge",
                      "apprentice", "beggar", "deviant", "scapegoat", "gnome", "bishop", "voudon"]

def change_names(): # This is just to automate the process of renaming character images to fit the code
    all_images = [f for f in os.listdir(os.path.join("Character Images"))]
    for i in range(len(all_images)):
        evil_pos = all_images[i].find("_e")
        good_pos = all_images[i].find("_g")
        if evil_pos > 0:
            os.rename(os.path.join("Character Images", all_images[i]), os.path.join("Character Images", all_images[i][:evil_pos] + "_evil.png"))
        elif good_pos > 0:
            os.rename(os.path.join("Character Images", all_images[i]), os.path.join("Character Images", all_images[i][:good_pos] + "_good.png"))

def claude_make_the_character_declaration_for_each_image_pair_make_no_mistakes():
    list_of_characters_already_processed_to_avoid_duplicates = []
    for i in range(len(standard_amy_order)):
        identification_of_the_character = standard_amy_order[i]
        if identification_of_the_character not in list_of_characters_already_processed_to_avoid_duplicates:
            list_of_characters_already_processed_to_avoid_duplicates.append(identification_of_the_character)
            print(identification_of_the_character.upper() + " = Character(\"" + identification_of_the_character + "\", \"" +
                  identification_of_the_character.capitalize() + "\", Alignment.GOOD, pg.image.load(os.path.join(\"Character Images\", \"" +
                  identification_of_the_character + "_good.png\")), pg.image.load(os.path.join(\"Character Images\", \"" +
                  identification_of_the_character + "_evil.png\")))")
    print("")
    print("characters = [", end="")
    for i in range(len(list_of_characters_already_processed_to_avoid_duplicates)):
        print(list_of_characters_already_processed_to_avoid_duplicates[i].upper() + ", ", end="")
    print("]")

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
    st_bluffs = []
    modal_info = []
    characters = [STEWARD, KNIGHT, CHEF, NOBLE, INVESTIGATOR, WASHERWOMAN, CLOCKMAKER, GRANDMOTHER, LIBRARIAN, SHUGENJA, PIXIE, BOUNTY_HUNTER, EMPATH, HIGH_PRIESTESS,
                  SAILOR, BALLOONIST, GENERAL, PREACHER, CHAMBERMAID, VILLAGEIDIOT, SNAKECHARMER, MATHEMATICIAN, KING, DREAMER, FORTUNETELLER, CULTLEADER,
                  FLOWERGIRL, TOWNCRIER, ORACLE, UNDERTAKER, INNKEEPER, MONK, GAMBLER, ACROBAT, EXORCIST, LYCANTHROPE, GOSSIP, SAVANT, ALSAAHIR, ENGINEER, NIGHTWATCHMAN,
                  COURTIER, SEAMSTRESS, PHILOSOPHER, HUNTSMAN, PROFESSOR, ARTIST, SLAYER, FISHERMAN, PRINCESS, JUGGLER, SOLDIER, ALCHEMIST, CANNIBAL, AMNESIAC, FARMER, MINSTREL,
                  RAVENKEEPER, SAGE, CHOIRBOY, BANSHEE, TEALADY, MAYOR, FOOL, VIRGIN, MAGICIAN, POPPYGROWER, PACIFIST, ATHEIST, HERMIT, BUTLER, GOON, OGRE, LUNATIC, DRUNK, TINKER,
                  RECLUSE, GOLEM, SWEETHEART, PLAGUEDOCTOR, KLUTZ, MOONCHILD, SAINT, BARBER, HATTER, MUTANT, POLITICIAN, ZEALOT, DAMSEL, SNITCH, HERETIC, PUZZLEMASTER, MEZEPHELES,
                  GODFATHER, POISONER, DEVILSADVOCATE, SPY, HARPY, WITCH, CERENOVUS, FEARMONGER, PITHAG, PSYCHOPATH, ASSASSIN, WIZARD, XAAN, MARIONETTE, WRAITH, SUMMONER, EVILTWIN,
                  GOBLIN, BOOMDANDY, MASTERMIND, SCARLETWOMAN, VIZIER, ORGANGRINDER, BOFFIN, BARON, YAGGABABBLE, PUKKA, LILMONSTA, NODASHII, IMP, SHABALOTH, OJO, KAZALI, PO, ZOMBUUL,
                  VIGORMORTIS, VORTOX, LEGION, FANGGU, LORDOFTYPHON, LLEECH, ALHADIKHIA, RIOT, LEVIATHAN, THIEF, BUREAUCRAT, BARISTA, HARLOT, BUTCHER, CACKLEJACK, GUNSLINGER, MATRON,
                  GANGSTER, BONECOLLECTOR, JUDGE, APPRENTICE, BEGGAR, DEVIANT, SCAPEGOAT, GNOME, BISHOP, VOUDON]
    all_friends = [ANGEL, BUDDHIST, DEUSEXFIASCO, DOOMSAYER, DUCHESS, FERRYMAN, FIBBIN, FIDDLER, HELLSLIBRARIAN, REVOLUTIONARY, SENTINEL, SPIRITOFIVORY, TOYMAKER,
                   BIGWIG, BOOTLEGGER, GARDENER, GODOFUG, HINDU, KNAVES, POPE, STORMCATCHER, TOR, VENTRILOQUIST, ZENOMANCER]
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

def refresh_modal_text_boxes():
    App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
    App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Search Character"]

ALLOWED_INPUTS = [pg.K_0, pg.K_1, pg.K_2, pg.K_3, pg.K_4, pg.K_5, pg.K_6, pg.K_7, pg.K_8, pg.K_9, pg.K_a, pg.K_b, pg.K_c, pg.K_d, pg.K_e, pg.K_f, pg.K_g, pg.K_h,
                  pg.K_i, pg.K_j, pg.K_k, pg.K_l, pg.K_m, pg.K_n, pg.K_o, pg.K_p, pg.K_q, pg.K_r, pg.K_s, pg.K_t, pg.K_u, pg.K_v, pg.K_w, pg.K_x, pg.K_y, pg.K_z, pg.K_SPACE,
                  pg.K_EXCLAIM, pg.K_QUESTION, pg.K_AMPERSAND, pg.K_ASTERISK, pg.K_AT, pg.K_PERCENT, pg.K_COMMA, pg.K_EQUALS, pg.K_GREATER, pg.K_LESS, pg.K_HASH, pg.K_LEFTPAREN,
                  pg.K_RIGHTPAREN, pg.K_COLON, pg.K_QUOTE, pg.K_SEMICOLON]