from setup import *
from text_box import TextBox
from button import Button
from token import Token
from seat import Seat
from player import Player

def update_scale():
    App.window_scale = App.width / 1600

def update_positions():
    for i in range(len(App.text_boxes)):
        App.text_boxes[i].update_sizes()
    for i in range(len(App.seats)):
        App.seats[i].token.update()
        App.seats[i].player.update()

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

def entered_ip(text):
    if text == "":
        App.host_ip = "Host"
    else:
        App.host_ip = text
    App.text_boxes.clear()
    setup_game()

def setup_game():
    for i in range(20):
        angle = (i / 20) * 2 * math.pi - (math.pi / 2)
        print("angle = " + str(angle))
        token_x = round(800 * App.window_scale) + math.cos(angle) * round(280 * App.window_scale)
        print("token x = " + str(token_x))
        token_y = round(450 * App.window_scale) + math.sin(angle) * round(280 * App.window_scale)
        print("token y = " + str(token_y))
        player_x = round(800 * App.window_scale) + math.cos(angle) * round(353 * App.window_scale)
        player_y = round(450 * App.window_scale) + math.sin(angle) * round(353 * App.window_scale)
        App.seats.append(Seat((token_x, token_y), i + 1, (player_x, player_y)))
    print("-------------")
    for i in range(20):
        App.seats[i].token.update()
        App.seats[i].player.update()

def draw_seats():
    for i in range(len(App.seats)):
        App.seats[i].player.draw()
    for i in range(len(App.seats)):
        App.seats[i].token.draw()
    for i in range(len(App.seats)):
        App.seats[i].player.draw_name()

def draw_screen():
    App.window.fill(App.dark_background)
    if not App.host_ip: # Display Starting Screen
        if len(App.text_boxes) == 0:
            App.text_boxes.append(TextBox("Leave Blank to Host", scale_pos(650, 200), scale_pos(300, 50), 20, entered_ip))
        display_text(["Death on the Church Steeple"], scale_pos(800, 20), anchor=Anchor.TOP_MIDDLE)
        display_text(["Enter Host IP:"], scale_pos(800, 160), 30, Anchor.TOP_MIDDLE)
        st_mode = Button("Storyteller Mode", scale_pos(800, 400), scale_pos(200, 40), 20)
        for i in range(len(App.text_boxes)):
            App.text_boxes[i].draw()
        if st_mode.clicked():
            App.host_ip = "ST"
            App.text_boxes.clear()
            setup_game()
    else: # Display Game
        draw_seats()

if __name__ == "__main__":
    while True:
        handle_events()
        draw_screen()
        pg.display.flip()
        CLOCK.tick(60)