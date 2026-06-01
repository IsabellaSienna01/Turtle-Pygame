import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Shapes Example")

clock = pygame.time.Clock()

running = True

while running:

    # EVENT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # DRAW
    screen.fill((255, 255, 255))

    # Rectangle (Kotak)
    pygame.draw.rect(screen, (255, 0, 0), (50, 50, 100, 100), 5)

    # # Circle (Lingkaran)
    # pygame.draw.circle(screen, (0, 255, 0), (400, 300), 50)

    # # Line (Garis)
    # pygame.draw.line(screen, (0, 0, 255), (0, 0), (800, 600), 5)

    # DISPLAY UPDATE
    pygame.display.update()

    clock.tick(60)

pygame.quit()