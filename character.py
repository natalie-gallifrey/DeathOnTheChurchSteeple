from enum import Enum

class Alignment(Enum):
    GOOD = 1
    EVIL = 2

class Character:
    def __init__(self, ident, name, default_alignment, good_image, evil_image = None, reminders = None, global_reminders = None):
        self.name = name
        self.ident = ident
        self.default_alignment = default_alignment
        self.font_size = 0
        self.images = {
            Alignment.GOOD: good_image,
            Alignment.EVIL: evil_image
        }
        self.og_good = good_image
        self.og_evil = evil_image
        self.reminders = reminders
        if not self.reminders:
            self.reminders = []
        self.global_reminders = global_reminders
        if not self.global_reminders:
            self.global_reminders = []