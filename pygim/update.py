import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Movement + Gravity")

clock = pygame.time.Clock()

x = 100
y = 100
width = 50
height = 50

running = True
score = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= 5

    if keys[pygame.K_RIGHT]:
        x += 5

    y += 3

    if y > HEIGHT - height:
        y = HEIGHT - height

    score += 1

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, (255, 0, 0), (x, y, width, height))

    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(text, (10, 10))

    pygame.display.update()

    clock.tick(60)

pygame.quit()