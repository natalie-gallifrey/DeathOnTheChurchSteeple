from setup import *

class TextBox:
    def __init__(self, empty_text, top_left, width_height, font_size, enter = None, change = None, start_input = ""):
        self.empty_text = empty_text
        self.top_left = top_left
        self.width_height = width_height
        self.font_size = font_size
        self.selected = False
        self.input = start_input
        self.rect = pg.Rect(top_left, width_height)
        self.enter = enter
        self.change = change

    def update_sizes(self):
        new_top = round((self.top_left[1] / App.prev_scale) * App.window_scale)
        new_left = round((self.top_left[0] / App.prev_scale) * App.window_scale)
        new_width = round((self.width_height[0] / App.prev_scale) * App.window_scale)
        new_height = round((self.width_height[1] / App.prev_scale) * App.window_scale)
        self.top_left = (new_left, new_top)
        self.width_height = (new_width, new_height)
        self.rect = pg.Rect(self.top_left, self.width_height)

    def draw(self):
        # Draw the Text Box
        act_colour = App.accent
        if self.selected:
            act_colour = App.selected
            if App.pressed_enter and self.enter:
                self.enter(self.input)
        pg.draw.rect(App.window, act_colour, self.rect, 5, 5)
        if self.input == "":
            display_text([self.empty_text], (self.top_left[0] + 7, self.top_left[1] + round(self.width_height[1] / 2)), self.font_size, Anchor.MIDDLE_LEFT, App.dark_background)
        else:
            display_text([self.input], (self.top_left[0] + 7, self.top_left[1] + round(self.width_height[1] / 2)), self.font_size, Anchor.MIDDLE_LEFT, App.text_colour)