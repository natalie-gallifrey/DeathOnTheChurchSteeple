from setup import *

def update_scale():
    App.window_scale = App.width / 1600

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

def display_text(lines, position, scale = 1, anchor = Anchor.TOP_LEFT):
    y = position[0]

def draw_screen():
    App.window.fill(App.dark_background)

if __name__ == "__main__":
    while True:
        handle_events()
        draw_screen()
        pg.display.flip()
        CLOCK.tick(60)