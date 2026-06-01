import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

player = pygame.image.load("player.png")
player = pygame.transform.scale(player, (300,300))
screen.blit(player, (350,250))

pygame.display.update()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()