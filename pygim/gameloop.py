import pygame

#  INIT
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game Loop Example")

clock = pygame.time.Clock()

#  GAME STATE
x = 100
y = 250
speed = 5

running = True

#  GAME LOOP
while running:

    # EVENT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed

    if keys[pygame.K_RIGHT]:
        x += speed

    if keys[pygame.K_UP]:
        y -= speed

    if keys[pygame.K_DOWN]:
        y += speed

    # DRAW
    screen.fill((30, 30, 30))  # background

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (x, y, 50, 50)
    )

    # DISPLAY UPDATE 
    pygame.display.update()

    # FPS
    clock.tick(60)

# QUIT
pygame.quit()