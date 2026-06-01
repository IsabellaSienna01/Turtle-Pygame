import pygame
import sys

pygame.init() # Inisialisasi semua modul pygame

# Setup Layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Pertama Saya")

# Setup Waktu
clock = pygame.time.Clock()
FPS = 60

running = True
while running:
    # 1. EVENT HANDLING (Input)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. UPDATE (Logika)
    # (Update posisi karakter dsb di sini)

    # 3. DRAWING (Render)
    screen.fill((0, 0, 0)) # Membersihkan layar (hitam)
    
    pygame.draw.circle(
        screen,
        (255, 0, 0),
        (400, 300),
        50
    )
    pygame.display.flip() 
    clock.tick(FPS)

pygame.quit()
sys.exit()