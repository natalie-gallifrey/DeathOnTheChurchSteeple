from setup import *
from text_box import TextBox
from button import Button
from token import Token
from seat import Seat
from reminder import Reminder
from player import Player, Storyteller

def update_scale():
    App.window_scale = App.width / 1600

def update_positions():
    # Update Text Boxes
    for i in range(len(App.text_boxes)):
        App.text_boxes[i].update_sizes()
    # Update Seats
    for i in range(len(App.seats)):
        App.seats[i].angle, App.seats[i].token_radius = App.seats[i].token.update()
        App.seats[i].player.update()
        App.seats[i].update_reminders()
    # Update Modal
    if len(App.modal_info) > 0:
        new_top = round((App.modal_info[0].top / App.prev_scale) * App.window_scale)
        new_left = round((App.modal_info[0].left / App.prev_scale) * App.window_scale)
        new_width = round((App.modal_info[0].width / App.prev_scale) * App.window_scale)
        new_height = round((App.modal_info[0].height / App.prev_scale) * App.window_scale)
        App.modal_info[0] = pg.Rect((new_left, new_top), (new_width, new_height))
    # Update Bluffs
    for i in range(3):
        App.st_bluffs[i].update()
    # Update Storytellers
    for i in range(len(App.storytellers)):
        App.storytellers[i].update()
    # Update Characters
    for i in range(len(App.characters)):
        App.characters[i].images[Alignment.GOOD] = pg.transform.smoothscale(App.characters[i].og_good, (round(80 * App.window_scale) - 6, round(80 * App.window_scale) - 6))
        App.characters[i].images[Alignment.EVIL] = pg.transform.smoothscale(App.characters[i].og_evil, (round(80 * App.window_scale) - 6, round(80 * App.window_scale) - 6))
        if App.characters[i].default_alignment == Alignment.GOOD:
            App.characters[i].reminder_image = pg.transform.smoothscale(App.characters[i].og_good, (round(40 * App.window_scale) - 4, round(40 * App.window_scale) - 4))
        elif App.characters[i].default_alignment == Alignment.EVIL:
            App.characters[i].reminder_image = pg.transform.smoothscale(App.characters[i].og_evil, (round(40 * App.window_scale) - 4, round(40 * App.window_scale) - 4))
        test_size = 10
        while GAME_FONT.get_rect(App.characters[i].name, size=int(test_size*App.height/900)).width > round(74 * App.window_scale):
            test_size -= 1
        App.characters[i].font_size = test_size
    for i in range(len(App.all_friends)):
        App.all_friends[i].images[Alignment.GOOD] = pg.transform.smoothscale(App.all_friends[i].og_good,
                                                                            (round(80 * App.window_scale) - 6,
                                                                             round(80 * App.window_scale) - 6))
        App.all_friends[i].reminder_image = pg.transform.smoothscale(App.all_friends[i].og_good,
                                                                    (round(40 * App.window_scale) - 4,
                                                                     round(40 * App.window_scale) - 4))
        test_size = 10
        while GAME_FONT.get_rect(App.all_friends[i].name, size=int(test_size*App.height/900)).width > round(74 * App.window_scale):
            test_size -= 1
        App.all_friends[i].font_size = test_size
    # Update Friends
    for i in range(len(App.st_friends)):
        App.st_friends[i].update()
    # Update Reminders from Modal
    if App.modal_info and isinstance(App.modal_info[1], Seat):
        for i in range(len(App.modal_info[3])):
            App.modal_info[3][i].rect.size = scale_pos(40, 40)
            App.modal_info[3][i].rect.center = (round((App.modal_info[3][i].rect.centerx / App.prev_scale) * App.window_scale), round((App.modal_info[3][i].rect.centery / App.prev_scale) * App.window_scale))
            App.modal_info[3][i].image = pg.transform.smoothscale(App.modal_info[3][i].og_image,
                                                                    (round(40 * App.window_scale) - 4,
                                                                     round(40 * App.window_scale) - 4))
            App.modal_info[3][i].calculate_text()
    App.prev_scale = App.window_scale

def search_friends(text_input):
    App.modal_info[2] = 1
    if text_input != "":
        App.modal_info[3].clear()
        for i in range(len(App.all_friends)):
            if text_input.upper() in App.all_friends[i].name.upper():
                App.modal_info[3].append(App.all_friends[i])
    else:
        App.modal_info[3] = App.all_friends.copy()

def handle_events():
    # Reset Inputs
    App.pressed_enter = False
    App.left_clicked = False
    App.right_clicked = False
    # Trigger Event Functions
    for event in pg.event.get():
        match event.type:
            case pg.QUIT:
                exit()
            case pg.MOUSEBUTTONUP:
                if event.button == 1: # Handle Left Click
                    for i in range(len(App.text_boxes)):
                        App.text_boxes[i].selected = False
                    App.left_clicked = True
                    for i in range(len(App.text_boxes)):
                        if App.text_boxes[i].rect.collidepoint(pg.mouse.get_pos()):
                            App.text_boxes[i].selected = True
                            App.left_clicked = False
                elif event.button == 3:
                    App.right_clicked = True
            case pg.KEYUP:
                if event.key == pg.K_F11:
                    if not App.fullscreen:
                        App.fullscreen = (App.width, App.height)
                        App.prev_scale = App.window_scale
                        App.window = pg.display.set_mode((MONITOR_WIDTH, MONITOR_HEIGHT), pg.FULLSCREEN)
                        App.width, App.height = MONITOR_WIDTH, MONITOR_HEIGHT
                        update_scale()
                        update_positions()
                    else:
                        App.width, App.height = App.fullscreen
                        App.window = pg.display.set_mode(App.fullscreen)
                        App.fullscreen = False
                        App.prev_scale = App.window_scale
                        update_scale()
                        update_positions()
                elif event.key == pg.K_F12 and App.host_ip == "ST":
                    refresh_modal_text_boxes()
                    App.modal_info = [pg.rect.Rect(scale_pos(300, 200), scale_pos(1000, 500)), "NPC", 1, App.all_friends.copy()]
                    App.text_boxes.append(TextBox("Search Character", scale_pos(1155, 233), scale_pos(135, 30), 14, change=search_friends))
                elif event.key == pg.K_RETURN:
                    App.pressed_enter = True
                elif event.key in ALLOWED_INPUTS:
                    for i in range(len(App.text_boxes)):
                        if App.text_boxes[i].selected:
                            potential_text = GAME_FONT.get_rect(App.text_boxes[i].input + event.unicode, size=App.text_boxes[i].font_size)
                            if potential_text.width <= App.text_boxes[i].width_height[0] - 10:
                                if event.key == pg.K_SPACE:
                                    App.text_boxes[i].input += " "
                                    if App.text_boxes[i].change:
                                        App.text_boxes[i].change(App.text_boxes[i].input)
                                else:
                                    App.text_boxes[i].input += event.unicode
                                    if App.text_boxes[i].change:
                                        App.text_boxes[i].change(App.text_boxes[i].input)
                elif event.key == pg.K_BACKSPACE:
                    for i in range(len(App.text_boxes)):
                        if App.text_boxes[i].selected and App.text_boxes[i].input != "":
                            App.text_boxes[i].input = App.text_boxes[i].input[:-1]
                            if App.text_boxes[i].change:
                                App.text_boxes[i].change(App.text_boxes[i].input)
                elif event.key == pg.K_RIGHT:
                    if App.host_ip and len(App.seats) < 20:
                        App.seats.append(Seat((0, 0), len(App.seats) + 1, (0, 0), 69, 420))
                        update_positions()
                elif event.key == pg.K_LEFT:
                    if App.host_ip and len(App.seats) > 5:
                        App.seats.pop()
                        update_positions()
                elif event.key == pg.K_UP and len(App.storytellers) != 3:
                    App.storytellers.append(Storyteller(len(App.storytellers)))
                elif event.key == pg.K_DOWN and len(App.storytellers) != 1:
                    App.storytellers.pop()

def entered_ip(text):
    if text == "":
        App.host_ip = "Host"
    else:
        App.host_ip = text
    App.text_boxes.clear()
    setup_game()

def setup_game():
    # Create ST Area
    App.storytellers.append(Storyteller(0))
    for i in range(3):
        App.st_bluffs.append(Token(scale_pos(80 + 90 * i, 330)))
    # Create Seats
    for i in range(11):
        angle = (i / 11) * 2 * math.pi - (math.pi / 2)
        token_x = round(800 * App.window_scale) + math.cos(angle) * round(280 * App.window_scale)
        token_y = round(450 * App.window_scale) + math.sin(angle) * round(280 * App.window_scale)
        player_x = round(800 * App.window_scale) + math.cos(angle) * round(353 * App.window_scale)
        player_y = round(450 * App.window_scale) + math.sin(angle) * round(353 * App.window_scale)
        App.seats.append(Seat((token_x, token_y), i + 1, (player_x, player_y), angle, round(280 * App.window_scale)))
    update_positions()

def draw_seats():
    for i in range(len(App.seats)):
        App.seats[i].player.draw()
    for i in range(len(App.seats)):
        App.seats[i].token.draw()
    try:
        for i in range(len(App.seats)):
            App.seats[i].player.draw_name()
            App.seats[i].draw_reminders()
    except IndexError:
        pass

def draw_st_area():
    for i in range(len(App.storytellers)):
        App.storytellers[i].draw()
    # Draw Bluffs
    display_text(["Demon Bluffs:"], (App.st_bluffs[1].rect.centerx, App.st_bluffs[1].rect.top - 10), 16, Anchor.BOTTOM_MIDDLE)
    for i in range(3):
        App.st_bluffs[i].draw()
    # Draw Friends
    if len(App.st_friends) > 0:
        display_text(["Game Friends:"], (App.st_bluffs[1].rect.centerx, round(450 * App.window_scale)), 16,
                     Anchor.BOTTOM_MIDDLE)
        try:
            for i in range(len(App.st_friends)):
                correct_pos = scale_pos(80 + 90 * (i % 3), 500 + 90 * (i // 3))
                if App.st_friends[i].rect.center != correct_pos:
                    App.st_friends[i].rect.center = correct_pos
                App.st_friends[i].draw()
        except IndexError:
            pass

def draw_modal():
    # Draw Background
    pg.draw.rect(App.window, App.dark_background, App.modal_info[0], border_radius=5)
    pg.draw.rect(App.window, App.accent, App.modal_info[0], 3, 5)
    # Handle Potential Nameplate Change
    if isinstance(App.modal_info[1], Player) or isinstance(App.modal_info[1], Storyteller):
        display_text(["Enter Player Name"], scale_pos(707, 463), 14, Anchor.BOTTOM_MIDDLE)
        display_text(["Enter Player Pronouns"], scale_pos(892, 463), 14, Anchor.BOTTOM_MIDDLE)
        update_button = Button("Update Details", scale_pos(800, 410), scale_pos(125, 42), 14)
        if update_button.clicked():
            if isinstance(App.modal_info[1], Player):
                App.modal_info[1].name = App.text_boxes[-2].input
                App.modal_info[1].pronoun = App.text_boxes[-1].input
                if App.text_boxes[-2].input in NAME_IMAGE:
                    App.modal_info[1].image = NAME_IMAGE[App.modal_info[1].name]
                    App.modal_info[1].update()
                else:
                    App.modal_info[1].image = None
            else:
                App.modal_info[1].name = App.text_boxes[-2].input
                App.modal_info[1].pronoun = App.text_boxes[-1].input
                if App.text_boxes[-2].input in NAME_IMAGE:
                    App.modal_info[1].image = NAME_IMAGE[App.modal_info[1].name]
                    App.modal_info[1].update()
                else:
                    App.modal_info[1].image = None
            App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
            App.modal_info = []
            App.left_clicked = False
    elif isinstance(App.modal_info[1], Token):
        alignment = None
        display_text(["Select Alignment:"], scale_pos(380, 230), 14, Anchor.BOTTOM_MIDDLE)
        if App.modal_info[2] == 0:
            alignment_button = Button("Default", scale_pos(380, 250), scale_pos(135, 30), 14)
            if alignment_button.clicked():
                App.modal_info[2] = 1
        elif App.modal_info[2] == 1:
            alignment = Alignment.GOOD
            alignment_button = Button("Good", scale_pos(380, 250), scale_pos(135, 30), 14)
            if alignment_button.clicked():
                App.modal_info[2] = 2
        else:
            alignment = Alignment.EVIL
            alignment_button = Button("Evil", scale_pos(380, 250), scale_pos(135, 30), 14)
            if alignment_button.clicked():
                App.modal_info[2] = 0
        display_text(["Search Character:"], scale_pos(1223, 225), 14, Anchor.BOTTOM_MIDDLE)
        for i in range(40 * (App.modal_info[4] - 1), min(len(App.modal_info[3]), 40 * App.modal_info[4])):
            if Token(scale_pos(390 + 90 * ((i - (40 * (App.modal_info[4] - 1))) % 10), 320 + 90 * ((i - (40 * (App.modal_info[4] - 1))) // 10)), "MENU", App.modal_info[3][i], alignment).draw(): return
        if App.modal_info[4] > 1:
            back_button = Button("Back", scale_pos(720, 670), scale_pos(80, 30), 14)
            if back_button.clicked():
                App.modal_info[4] -= 1
        if len(App.modal_info[3]) > 40 * App.modal_info[4]:
            next_button = Button("Next", scale_pos(880, 670), scale_pos(80, 30), 14)
            if next_button.clicked():
                App.modal_info[4] += 1
    elif isinstance(App.modal_info[1], Seat):
        if not App.modal_info[3]:
            reminder_num = 0
            # Add Global Reminders
            for i in range(len(App.characters)):
                for x in range(len(App.characters[i].global_reminders)):
                    App.modal_info[3].append(Reminder(App.characters[i].global_reminders[x], App.characters[i].reminder_image, pg.rect.Rect(scale_pos(350 + 45 * ((reminder_num % 160) % 20), 280 + 45 * ((reminder_num % 160) // 20)), scale_pos(40, 40)), App.characters[i].images[App.characters[i].default_alignment]))
                    reminder_num += 1
            for i in range(len(App.all_friends)):
                for x in range(len(App.all_friends[i].global_reminders)):
                    App.modal_info[3].append(Reminder(App.all_friends[i].global_reminders[x], App.all_friends[i].reminder_image, pg.rect.Rect(scale_pos(350 + 45 * ((reminder_num % 160) % 20), 280 + 45 * ((reminder_num % 160) // 20)), scale_pos(40, 40)), App.all_friends[i].images[App.all_friends[i].default_alignment]))
                    reminder_num += 1
            # Add Reminders
            for i in range(len(App.characters)):
                for x in range(len(App.characters[i].reminders)):
                    App.modal_info[3].append(Reminder(App.characters[i].reminders[x], App.characters[i].reminder_image, pg.rect.Rect(scale_pos(350 + 45 * ((reminder_num % 160) % 20), 280 + 45 * ((reminder_num % 160) // 20)), scale_pos(40, 40)), App.characters[i].images[App.characters[i].default_alignment]))
                    reminder_num += 1
            for i in range(len(App.all_friends)):
                for x in range(len(App.all_friends[i].reminders)):
                    App.modal_info[3].append(Reminder(App.all_friends[i].reminders[x], App.all_friends[i].reminder_image, pg.rect.Rect(scale_pos(350 + 45 * ((reminder_num % 160) % 20), 280 + 45 * ((reminder_num % 160) // 20)), scale_pos(40, 40)), App.all_friends[i].images[App.all_friends[i].default_alignment]))
                    reminder_num += 1
        for i in range(160 * (App.modal_info[2] - 1), min(len(App.modal_info[3]), 160 * App.modal_info[2])):
            pg.draw.rect(App.window, App.dark_background, App.modal_info[3][i].rect, border_radius=5)
            pg.draw.rect(App.window, App.accent, App.modal_info[3][i].rect, 2, 5)
            App.window.blit(App.modal_info[3][i].image, (App.modal_info[3][i].rect.left + 2, App.modal_info[3][i].rect.top - 2))
            App.modal_info[3][i].draw_text()
            if App.modal_info[3][i].rect.collidepoint(pg.mouse.get_pos()) and App.left_clicked:
                App.modal_info[1].reminders.insert(-1, App.modal_info[3][i])
                App.modal_info[1].update_reminders()
                App.modal_info = []
                return
        if App.modal_info[2] > 1:
            back_button = Button("Back", scale_pos(720, 670), scale_pos(80, 30), 14)
            if back_button.clicked():
                App.modal_info[2] -= 1
        if len(App.modal_info[3]) > 160 * App.modal_info[2]:
            next_button = Button("Next", scale_pos(880, 670), scale_pos(80, 30), 14)
            if next_button.clicked():
                App.modal_info[2] += 1
    elif App.modal_info[1] == "NPC":
        display_text(["Search Friend:"], scale_pos(1223, 225), 14, Anchor.BOTTOM_MIDDLE)
        for i in range(40 * (App.modal_info[2] - 1), min(len(App.modal_info[3]), 40 * App.modal_info[2])):
            if Token(scale_pos(390 + 90 * ((i - (40 * (App.modal_info[2] - 1))) % 10), 320 + 90 * ((i - (40 * (App.modal_info[2] - 1))) // 10)), "NPC", App.modal_info[3][i]).draw(): return
        if App.modal_info[2] > 1:
            back_button = Button("Back", scale_pos(720, 670), scale_pos(80, 30), 14)
            if back_button.clicked():
                App.modal_info[2] -= 1
        if len(App.modal_info[3]) > 40 * App.modal_info[2]:
            next_button = Button("Next", scale_pos(880, 670), scale_pos(80, 30), 14)
            if next_button.clicked():
                App.modal_info[2] += 1
    # Close if Clicked Outside
    if App.left_clicked and not App.modal_info[0].collidepoint(pg.mouse.get_pos()):
        refresh_modal_text_boxes()
        App.modal_info = []
        App.left_clicked = False


def draw_screen():
    App.window.fill(App.light_background)
    if not App.host_ip: # Display Starting Screen
        if len(App.text_boxes) == 0:
            App.text_boxes.append(TextBox("Leave Blank to Host", scale_pos(650, 200), scale_pos(300, 50), 20, entered_ip))
        display_text(["Death on the Church Steeple"], scale_pos(800, 20), anchor=Anchor.TOP_MIDDLE)
        display_text(["Enter Host IP:"], scale_pos(800, 160), 30, Anchor.TOP_MIDDLE)
        st_mode = Button("Storyteller Mode", scale_pos(800, 400), scale_pos(200, 40), 20)
        for i in range(len(App.text_boxes)):
            App.text_boxes[i].draw()
        if True: # To Bring Back the Starting Screen, replace "True" with "st_mode.clicked()"
            App.host_ip = "ST"
            App.text_boxes.clear()
            setup_game()
    else: # Display Game
        draw_st_area()
        draw_seats()
        if len(App.modal_info) > 0:
            draw_modal()
        for i in range(len(App.text_boxes)):
            App.text_boxes[i].draw()

if __name__ == "__main__":
    while True:
        handle_events()
        draw_screen()
        pg.display.flip()
        CLOCK.tick(20)