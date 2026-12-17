from setup import *
from text_box import TextBox

def update_scale():
    App.window_scale = App.width / 1600

def update_positions():
    for i in range(len(App.text_boxes)):
        App.text_boxes[i].update_sizes()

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

def entered_ip(text):
    App.host_ip = text

def draw_screen():
    App.window.fill(App.dark_background)
    if not App.host_ip: # Display Starting Screen
        if len(App.text_boxes) == 0:
            App.text_boxes.append(TextBox("Leave Blank to Host", scale_pos(650, 200), scale_pos(300, 50), 20, entered_ip))
        display_text(["Death on the Church Steeple"], scale_pos(800, 20), anchor=Anchor.TOP_MIDDLE)
        display_text(["Enter Host IP:"], scale_pos(800, 160), 30, Anchor.TOP_MIDDLE)
        for i in range(len(App.text_boxes)):
            App.text_boxes[i].draw()

if __name__ == "__main__":
    while True:
        handle_events()
        draw_screen()
        pg.display.flip()
        CLOCK.tick(60)