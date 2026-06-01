import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Sprite Example")

clock = pygame.time.Clock()

#SPRITE CLASS
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # image (visual sprite)
        self.image = pygame.Surface((50, 50))
        self.image.fill((255, 0, 0))  # merah

        # rect (posisi + collision)
        self.rect = self.image.get_rect()

        self.rect.x = 100
        self.rect.y = 100

        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        if keys[pygame.K_UP]:
            self.rect.y -= self.speed

        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed


# CREATE SPRITE GROUP
player = Player()

all_sprites = pygame.sprite.Group()
all_sprites.add(player)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()

    screen.fill((30, 30, 30))
    all_sprites.draw(screen)

    pygame.display.update()

    clock.tick(60)

pygame.quit()