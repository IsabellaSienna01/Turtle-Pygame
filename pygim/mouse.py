import pygame

# Inisialisasi pygame
pygame.init()

# Membuat window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mouse Follower")

# Mengatur FPS
clock = pygame.time.Clock()

running = True

while running:

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mengambil posisi mouse saat ini
    mx, my = pygame.mouse.get_pos()

    # Membersihkan layar
    screen.fill((255, 255, 255))

    # Menggambar lingkaran di posisi mouse
    pygame.draw.circle(
        screen,
        (255, 0, 0),
        (mx, my),
        20
    )

    # Menampilkan perubahan ke layar
    pygame.display.update()

    # Maksimal 60 FPS
    clock.tick(60)

pygame.quit()