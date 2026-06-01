import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.draw.circle(screen, (255, 0, 0), (400, 300), 50)
pygame.display.update()

pygame.quit()
