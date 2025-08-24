import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Collision Game")

# Colors
BACKGROUND = (20, 30, 50)
PLAYER_COLOR = (50, 180, 255)
ENEMY_COLOR = (255, 80, 80)
TEXT_COLOR = (230, 230, 230)
PARTICLE_COLORS = [(255, 180, 60), (255, 220, 120), (255, 160, 40)]

# Player class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.circle(self.image, PLAYER_COLOR, (20, 20), 20)
        pygame.draw.circle(self.image, (255, 255, 255), (28, 15), 6)
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT//2))
        self.speed = 5
        
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
            
        # Keep player on screen
        self.rect.left = max(self.rect.left, 0)
        self.rect.right = min(self.rect.right, WIDTH)
        self.rect.top = max(self.rect.top, 0)
        self.rect.bottom = min(self.rect.bottom, HEIGHT)

# Enemy class
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = random.randint(25, 45)
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        
        # Draw enemy with a more interesting shape
        pygame.draw.circle(self.image, ENEMY_COLOR, (self.size//2, self.size//2), self.size//2)
        pygame.draw.circle(self.image, (40, 40, 40), (self.size//2, self.size//2), self.size//4)
        
        # Random position but not too close to player
        while True:
            x = random.randint(50, WIDTH - 50)
            y = random.randint(50, HEIGHT - 50)
            # Ensure enemies don't spawn too close to the center (player start)
            if ((x - WIDTH//2)**2 + (y - HEIGHT//2)**2) > 10000:
                break
                
        self.rect = self.image.get_rect(center=(x, y))
        self.speed_x = random.uniform(-2.0, 2.0)
        self.speed_y = random.uniform(-2.0, 2.0)
        
    def update(self):
        # Move the enemy
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        # Bounce off the walls
        if self.rect.left <= 0 or self.rect.right >= WIDTH:
            self.speed_x *= -1
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y *= -1

# Particle effect for collisions
class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(3, 8)
        self.color = random.choice(PARTICLE_COLORS)
        self.speed_x = random.uniform(-3, 3)
        self.speed_y = random.uniform(-3, 3)
        self.lifetime = random.randint(20, 30)
        
    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.lifetime -= 1
        self.size = max(0, self.size - 0.1)
        
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), int(self.size))

# Create sprite groups
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
particles = []

# Create player
player = Player()
all_sprites.add(player)

# Create enemies
for _ in range(7):
    enemy = Enemy()
    all_sprites.add(enemy)
    enemies.add(enemy)

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Game clock
clock = pygame.time.Clock()

# Main game loop
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    
    # Update
    all_sprites.update()
    
    # Check for collisions
    collisions = pygame.sprite.spritecollide(player, enemies, True)
    for enemy in collisions:
        score += 1
        # Create particles at collision point
        for _ in range(15):
            particles.append(Particle(enemy.rect.centerx, enemy.rect.centery))
    
    # Update particles
    for particle in particles[:]:
        particle.update()
        if particle.lifetime <= 0:
            particles.remove(particle)
    
    # Draw everything
    screen.fill(BACKGROUND)
    
    # Draw particles
    for particle in particles:
        particle.draw(screen)
    
    # Draw sprites
    all_sprites.draw(screen)
    
    # Draw score
    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (10, 10))
    
    # Draw instructions
    instructions = font.render("Use arrow keys or WASD to move", True, TEXT_COLOR)
    screen.blit(instructions, (WIDTH//2 - instructions.get_width()//2, HEIGHT - 40))
    
    # Refresh the display
    pygame.display.flip()
    
    # Control game speed
    clock.tick(60)

# Quit the game
pygame.quit()
sys.exit()