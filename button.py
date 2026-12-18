from setup import *

class Button:
    def __init__(self, text, pos, size, font_size, anchor = Anchor.CENTER):
        self.rect = pg.rect.Rect(pos, size)
        self.text = text
        self.pos = pos
        self.size = size
        self.font_size = font_size
        self.anchor = anchor
        match anchor:
            case Anchor.CENTER:
                self.rect = pg.rect.Rect((pos[0] - size[0] // 2, pos[1] - size[1] // 2), size)
        self.draw()

    def draw(self):
        act_colour = App.accent
        if self.rect.collidepoint(pg.mouse.get_pos()):
            act_colour = App.selected
        pg.draw.rect(App.window, act_colour, self.rect, 5, 5)
        display_text([self.text], self.rect.center, self.font_size, Anchor.CENTER)

    def clicked(self):
        if self.rect.collidepoint(pg.mouse.get_pos()) and App.left_clicked:
            App.left_clicked = False
            return True
        return False