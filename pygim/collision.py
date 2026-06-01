import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# PLAYER
player = pygame.Rect(100, 100, 50, 50)

# ENEMY
enemy = pygame.Rect(400, 300, 50, 50)

speed = 5
running = True

while running:

    # ===== EVENT =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ===== UPDATE =====
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= speed

    if keys[pygame.K_RIGHT]:
        player.x += speed

    if keys[pygame.K_UP]:
        player.y -= speed

    if keys[pygame.K_DOWN]:
        player.y += speed

    # COLLISION CHECK
    if player.colliderect(enemy):
        print("COLLISION DETECTED!")

    # ===== DRAW =====
    screen.fill((30, 30, 30))

    pygame.draw.rect(screen, (0, 255, 0), player)
    pygame.draw.rect(screen, (255, 0, 0), enemy)

    pygame.display.update()
    clock.tick(60)

pygame.quit()