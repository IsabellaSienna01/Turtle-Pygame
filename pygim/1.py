import pygame

# 1. Menginisialisasi seluruh modul pygame
pygame.init()

# 2. Membuat jendela berukuran 800x600
screen = pygame.display.set_mode((800, 600))

# 3. Mengubah judul jendela
pygame.display.set_caption("Demo Inisialisasi Pygame")

running = True

while running:

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mengisi layar dengan warna putih
    screen.fill((255, 255, 255))

    # Menggambar lingkaran merah
    pygame.draw.circle(
        screen,
        (255, 0, 0),
        (400, 300),
        50
    )

    # 4. Memperbarui seluruh layar
    pygame.display.flip()

# 5. Menutup pygame
pygame.quit()