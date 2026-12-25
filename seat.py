from setup import *
from token import Token
from player import Player
from reminder import Reminder

class Seat:
    def __init__(self, token_pos, seat_num, player_pos, angle, radius):
        # Create Token and Player
        self.token = Token(token_pos, seat_num)
        self.player = Player(player_pos, seat_num, self.token)
        self.angle = angle
        self.token_radius = radius
        self.reminders = [Reminder()]

    def update_reminders(self):
        reminder_size = scale_pos(40, 40)
        current_radius = self.token_radius - round(70 * App.window_scale)
        for i in range(len(self.reminders)):
            self.reminders[i].rect.size = reminder_size
            self.reminders[i].rect.center = (round(800 * App.window_scale) + math.cos(self.angle) * current_radius, round(450 * App.window_scale) + math.sin(self.angle) * current_radius)
            current_radius -= reminder_size[0] + 10
            if self.reminders[i].text[0] is not None:
                self.reminders[i].calculate_text()
            if self.reminders[i].image:
                self.reminders[i].image = pg.transform.smoothscale(self.reminders[i].og_image, (round(40 * App.window_scale) - 4, round(40 * App.window_scale) - 4))

    def draw_reminders(self):
        for i in range(len(self.reminders)):
            if i != len(self.reminders) - 1 or self.reminders[i].rect.collidepoint(pg.mouse.get_pos()):
                pg.draw.rect(App.window, App.dark_background, self.reminders[i].rect, border_radius=5)
                pg.draw.rect(App.window, App.accent, self.reminders[i].rect, 2, 5)
                if self.reminders[i].image:
                    App.window.blit(self.reminders[i].image, (self.reminders[i].rect.left + 2, self.reminders[i].rect.top - 2))
                    self.reminders[i].draw_text()
                if i == len(self.reminders) - 1 and App.left_clicked and not App.modal_info:
                    App.left_clicked = False
                    refresh_modal_text_boxes()
                    App.modal_info = [pg.rect.Rect(scale_pos(300, 200), scale_pos(1000, 500)), self, 1, []]
                elif i != len(self.reminders) - 1 and self.reminders[i].rect.collidepoint(pg.mouse.get_pos()) and App.right_clicked and not App.modal_info:
                    self.reminders.remove(self.reminders[i])
                    self.update_reminders()
                    App.right_clicked = False