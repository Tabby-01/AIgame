import pygame as pg

# ==================================================
# 1. КОНСТАНТИ ГРИ
# ==================================================
FPS = 60
WIDTH, HEIGHT = 700, 450
START_POS = (320, 300)
PLAYER_SPEED = 5

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BORDER_COLOR = (192, 189, 169)

# ==================================================
# 2. ІНІЦІАЛІЗАЦІЯ PYGAME
# ==================================================
pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
clock = pg.time.Clock()

# ==================================================
# 3. ЗАВАНТАЖЕННЯ ЗОБРАЖЕНЬ
# ==================================================

images = {
    'bg': pg.image.load('img/Background.png').convert(),
    'player': {
        'rear':  pg.image.load('img/cab_rear.png').convert_alpha(),
        'front': pg.image.load('img/cab_front.png').convert_alpha(),
        'left':  pg.image.load('img/cab_left.png').convert_alpha(),
        'right': pg.image.load('img/cab_right.png').convert_alpha(),
    },
    #'hotel': pg.transform.scale(pg.image.load('img/hotel.png').convert_alpha(), HOTEL_SIZE),
    'passenger': pg.image.load('img/passenger.png').convert_alpha(),
    'parking': pg.image.load('img/parking.png').convert_alpha(),
}

border_mask = pg.mask.from_threshold(images['bg'], BORDER_COLOR, (15, 15, 15))

# ==================================================
# 4. ПЕРЕВІРКА АВАРІЇ
# ==================================================

def is_crashing():
    car_mask = pg.mask.from_surface(images['player'][player_view])
    return border_mask.overlap(car_mask, (player_rect.x, player_rect.y)) is not None

# ==================================================
# 5. СТАН ГРИ
# ==================================================

player_view = 'rear'
player_rect = images['player']['rear'].get_rect(topleft=START_POS)

# ==================================================
# 6. ПЕРЕВІРКИ: АВАРІЯ, ПІДБІР ПАСАЖИРА, ПРИБУТТЯ ДО ГОТЕЛЮ
# ==================================================

# ==================================================
# 7. МАЛЮВАННЯ
# ==================================================

def draw_game():
    screen.blit(images['bg'], (0, 0))
    screen.blit(images['player'][player_view], player_rect)
    pg.display.flip()

# ==================================================
# 8. ГОЛОВНИЙ ЦИКЛ ГРИ: події → клавіші → рух → перевірки → малювання
# ==================================================

run = True
while run:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False

    keys = pg.key.get_pressed()
    dx, dy = 0, 0

    if keys[pg.K_RIGHT]:
        dx = 1
        player_view = 'right'
    elif keys[pg.K_LEFT]:
        dx = -1
        player_view = 'left'
    elif keys[pg.K_UP]:
        dy = -1
        player_view = 'rear'
    elif keys[pg.K_DOWN]:
        dy = 1
        player_view = 'front'

    old_x = player_rect.x
    player_rect.x += PLAYER_SPEED * dx
    if is_crashing():
        player_rect.x = old_x

    old_y = player_rect.y
    player_rect.y += PLAYER_SPEED * dy
    if is_crashing():
        player_rect.y = old_y

    draw_game()

pg.quit()
