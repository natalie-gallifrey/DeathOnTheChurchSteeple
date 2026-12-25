from setup import *

class Reminder:
    def __init__(self, txt = None, image = None, rect = None, og_image = None, is_custom = False):
        self.text = [txt]
        self.og_txt = txt
        self.image = image
        self.og_image = og_image
        self.font_size = 0
        self.is_custom = is_custom
        if not rect:
            self.rect = pg.rect.Rect((0, 0), (0, 0))
        else:
            self.rect = rect
        if txt:
            self.calculate_text()

    def draw_text(self):
        y_diff = 0
        for i in range(len(self.text)):
            line = self.text[i]
            line_rect = GAME_FONT.get_rect(line, size=self.font_size)
            GAME_FONT.render_to(App.window, (self.rect.centerx - line_rect.width // 2, self.rect.bottom - line_rect.height - 3 - y_diff), line, App.text_colour, size=self.font_size)
            y_diff += line_rect.height + 3

    def calculate_text(self):
        self.font_size = int(9 * App.height / 900)
        max_width = self.rect.width - 5
        words = self.og_txt.split()
        longest_word = max(words, key=len)
        while GAME_FONT.get_rect(longest_word, size=self.font_size).width > max_width:
            self.font_size -= 1
        self.text = []
        current_line = ""
        for i in range(len(words)):
            if GAME_FONT.get_rect(current_line + words[i], size=self.font_size).width > max_width:
                self.text.append(current_line.strip())
                current_line = words[i]
            else:
                current_line += " " + words[i] + " "
        self.text.append(current_line.strip())
        self.text.reverse()