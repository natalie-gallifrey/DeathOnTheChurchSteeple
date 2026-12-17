from setup import *

def update_scale():
    App.window_scale = App.width / 1600

def scale_pos(pos_0, pos_1):
    return round(pos_0 * App.window_scale), round(pos_1 * App.window_scale)

def handle_events():
    for event in pg.event.get():
        match event.type:
            case pg.QUIT:
                exit()
            case pg.KEYUP:
                if event.key == pg.K_F11:
                    if not App.fullscreen:
                        App.fullscreen = (App.width, App.height)
                        App.window = pg.display.set_mode((MONITOR_WIDTH, MONITOR_HEIGHT), pg.FULLSCREEN)
                        App.width, App.height = MONITOR_WIDTH, MONITOR_HEIGHT
                        update_scale()
                    else:
                        App.width, App.height = App.fullscreen
                        App.window = pg.display.set_mode(App.fullscreen)
                        App.fullscreen = False
                        update_scale()

def display_text(lines, position, font_size = 50, anchor = Anchor.TOP_LEFT):
    y = 0
    for i in range(len(lines)):
        line = lines[i]
        line_rect = GAME_FONT.get_rect(line, size=int(font_size*App.height/900))
        match anchor:
            case Anchor.TOP_MIDDLE:
                GAME_FONT.render_to(App.window, (position[0] - round(line_rect.width / 2), position[1] + y), line, App.text_colour, size=int(font_size*App.height/900))
                y += line_rect.height + 5

def draw_screen():
    App.window.fill(App.dark_background)
    display_text(["Death on the Church Steeple"], scale_pos(800, 20), anchor=Anchor.TOP_MIDDLE)

if __name__ == "__main__":
    while True:
        handle_events()
        draw_screen()
        pg.display.flip()
        CLOCK.tick(60)