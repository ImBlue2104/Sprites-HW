import pygame

# Initialize Pygame
pygame.init()

# Screen settings
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Two Sprites Example")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Sprite class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])  # Create blank surface
        self.image.fill(color)                        # Fill with color
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)                    # Set position
        self.speed = 4                                # Movement speed

    def move_with_keys(self):
        """Move sprite with arrow keys"""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

sprite_1 = Sprite(RED, 40, 40, 100, 100)   # This one will move
sprite_2 = Sprite(BLUE, 40, 40, 300, 200)   # This one stays still

# Group to hold all sprites
all_sprites = pygame.sprite.Group()
all_sprites.add(sprite_1)
all_sprites.add(sprite_2)

# Main loop
running = True
clock = pygame.time.Clock()

while running:
    # --- Event handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Game logic ---
    sprite_1.move_with_keys()  # Move only the player sprite
   
    # --- Drawing ---
    screen.fill(WHITE)       # Clear screen
    all_sprites.draw(screen) # Draw both sprites
    pygame.display.flip()    # Update display

    clock.tick(60)           # Limit FPS

pygame.quit()
