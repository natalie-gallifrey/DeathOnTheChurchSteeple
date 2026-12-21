from setup import *
from text_box import TextBox
from button import Button
from token import Token
from seat import Seat
from reminder import Reminder
from player import Player

def update_scale():
    App.window_scale = App.width / 1600

def update_positions():
    for i in range(len(App.text_boxes)):
        App.text_boxes[i].update_sizes()
    for i in range(len(App.seats)):
        App.seats[i].angle, App.seats[i].token_radius = App.seats[i].token.update()
        App.seats[i].player.update()
    if len(App.st_rects) > 0:
        App.st_rects[0] = pg.rect.Rect(scale_pos(20, 20), scale_pos(93, 93))
        App.st_rects[1] = pg.rect.Rect(scale_pos(10, 113), scale_pos(115, 42))
    if len(App.modal_info) > 0:
        new_top = round((App.modal_info[0].top / App.prev_scale) * App.window_scale)
        new_left = round((App.modal_info[0].left / App.prev_scale) * App.window_scale)
        new_width = round((App.modal_info[0].width / App.prev_scale) * App.window_scale)
        new_height = round((App.modal_info[0].height / App.prev_scale) * App.window_scale)
        App.modal_info[0] = pg.Rect((new_left, new_top), (new_width, new_height))
    if App.st_nameplate[2]:
        App.st_nameplate[2] = pg.transform.smoothscale(NAME_IMAGE[App.st_nameplate[0]], (round(93 * App.window_scale) - 6, round(93 * App.window_scale) - 6))
    for i in range(3):
        App.st_bluffs[i].update()
    App.st_token.update()
    App.prev_scale = App.window_scale

def handle_events():
    # Reset Inputs
    App.pressed_enter = False
    App.left_clicked = False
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
                elif event.key == pg.K_RETURN:
                    App.pressed_enter = True
                elif event.key in ALLOWED_INPUTS:
                    for i in range(len(App.text_boxes)):
                        if App.text_boxes[i].selected:
                            potential_text = GAME_FONT.get_rect(App.text_boxes[i].input + event.unicode, size=App.text_boxes[i].font_size)
                            if potential_text.width <= App.text_boxes[i].width_height[0] - 10:
                                if event.key == pg.K_SPACE:
                                    App.text_boxes[i].input += " "
                                else:
                                    App.text_boxes[i].input += event.unicode
                elif event.key == pg.K_BACKSPACE:
                    for i in range(len(App.text_boxes)):
                        if App.text_boxes[i].selected and App.text_boxes[i].input != "":
                            App.text_boxes[i].input = App.text_boxes[i].input[:-1]
                elif event.key == pg.K_RIGHT:
                    if App.host_ip and len(App.seats) < 20:
                        App.seats.append(Seat((0, 0), len(App.seats) + 1, (0, 0), 69, 420))
                        update_positions()
                elif event.key == pg.K_LEFT:
                    if App.host_ip and len(App.seats) > 5:
                        App.seats.pop()
                        update_positions()

def entered_ip(text):
    if text == "":
        App.host_ip = "Host"
    else:
        App.host_ip = text
    App.text_boxes.clear()
    setup_game()

def setup_game():
    # Create ST Area
    App.st_rects.append(pg.rect.Rect(scale_pos(20, 20), scale_pos(93, 93)))
    App.st_rects.append(pg.rect.Rect(scale_pos(10, 113), scale_pos(115, 42)))
    App.st_token = Token(scale_pos(66, 195), "ST")
    bluff_x = 0
    for i in range(3):
        App.st_bluffs.append(Token(scale_pos(80 + 90 * bluff_x, 330)))
        bluff_x += 1
    # Create Seats
    for i in range(11):
        angle = (i / 11) * 2 * math.pi - (math.pi / 2)
        token_x = round(800 * App.window_scale) + math.cos(angle) * round(280 * App.window_scale)
        token_y = round(450 * App.window_scale) + math.sin(angle) * round(280 * App.window_scale)
        player_x = round(800 * App.window_scale) + math.cos(angle) * round(353 * App.window_scale)
        player_y = round(450 * App.window_scale) + math.sin(angle) * round(353 * App.window_scale)
        App.seats.append(Seat((token_x, token_y), i + 1, (player_x, player_y), angle, round(280 * App.window_scale)))

def draw_seats():
    for i in range(len(App.seats)):
        App.seats[i].player.draw()
    for i in range(len(App.seats)):
        App.seats[i].token.draw()
    for i in range(len(App.seats)):
        App.seats[i].player.draw_name()

def draw_st_area():
    # Draw ST Image
    for i in range(2):
        pg.draw.rect(App.window, App.dark_background, App.st_rects[i], border_radius=5)
        if i == 0 and App.st_nameplate[2]:
            App.window.blit(App.st_nameplate[2], (App.st_rects[i].left + 3, App.st_rects[i].top + 3))
        pg.draw.rect(App.window, App.accent, App.st_rects[i],3, 5)
    # Draw Name and Pronoun Text
    display_text([App.st_nameplate[0]], (App.st_rects[1].centerx, App.st_rects[1].top + 10), 12, Anchor.TOP_MIDDLE)
    display_text([App.st_nameplate[1]], (App.st_rects[1].centerx, App.st_rects[1].bottom - 10), 10, Anchor.BOTTOM_MIDDLE)
    # Draw ST Token
    App.st_token.draw()
    # Draw Bluffs
    display_text(["Demon Bluffs:"], (App.st_bluffs[1].rect.centerx, App.st_bluffs[1].rect.top - 10), 16, Anchor.BOTTOM_MIDDLE)
    for i in range(3):
        App.st_bluffs[i].draw()
    # Check if Nameplate is Clicked
    if App.left_clicked and App.st_rects[1].collidepoint(pg.mouse.get_pos()):
        App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
        App.left_clicked = False
        App.modal_info = [pg.rect.Rect(scale_pos(600, 375), scale_pos(400, 150)), "ST"]
        App.text_boxes.append(TextBox("Enter Name", scale_pos(650, 473), scale_pos(115, 42), 12, None, App.st_nameplate[0]))
        App.text_boxes.append(TextBox("Enter Name", scale_pos(835, 473), scale_pos(115, 42), 10, None, App.st_nameplate[1]))

def draw_modal():
    # Draw Background
    pg.draw.rect(App.window, App.dark_background, App.modal_info[0], border_radius=5)
    pg.draw.rect(App.window, App.accent, App.modal_info[0], 3, 5)
    # Handle Potential Nameplate Change
    if isinstance(App.modal_info[1], Player) or App.modal_info[1] == "ST":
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
                App.st_nameplate[0] = App.text_boxes[-2].input
                App.st_nameplate[1] = App.text_boxes[-1].input
                if App.text_boxes[-2].input in NAME_IMAGE:
                    App.st_nameplate[2] = NAME_IMAGE[App.st_nameplate[0]]
                    update_positions()
                else:
                    App.st_nameplate[2] = None
            App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
            App.modal_info = []
            App.left_clicked = False
    # Close if Clicked Outside
    if App.left_clicked and not App.modal_info[0].collidepoint(pg.mouse.get_pos()):
        if isinstance(App.modal_info[1], Player) or App.modal_info[1] == "ST":
            App.text_boxes[:] = [x for x in App.text_boxes if not x.empty_text == "Enter Name"]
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