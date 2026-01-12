import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Clock
clock = pygame.time.Clock()

# Colors
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

# Bird settings
bird_x = 100
bird_y = 300
bird_radius = 20
bird_velocity = 0
gravity = 0.5
jump_power = -8

# Pipe settings
pipe_width = 60
pipe_gap = 150
pipe_velocity = 3
pipes = []

# Game state
score = 0
font = pygame.font.SysFont("Arial", 32)

# Function to create new pipes
def create_pipe():
    y = random.randint(150, 400)
    top_rect = pygame.Rect(SCREEN_WIDTH, 0, pipe_width, y - pipe_gap)
    bottom_rect = pygame.Rect(SCREEN_WIDTH, y, pipe_width, SCREEN_HEIGHT - y)
    return top_rect, bottom_rect

# Add first pipe
pipes.append(create_pipe())

# Restart function
def reset_game():
    global bird_y, bird_velocity, pipes, score
    bird_y = 300
    bird_velocity = 0
    pipes = [create_pipe()]
    score = 0

# Game loop
running = True
while running:
    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = jump_power
            if event.key == pygame.K_r:  # Restart game
                reset_game()

    # Apply gravity
    bird_velocity += gravity
    bird_y += bird_velocity

    # Move pipes
    for i, (top_rect, bottom_rect) in enumerate(pipes):
        top_rect.x -= pipe_velocity
        bottom_rect.x -= pipe_velocity

    # Add new pipes
    if pipes[-1][0].x < SCREEN_WIDTH - 200:
        pipes.append(create_pipe())

    # Remove off-screen pipes
    if pipes[0][0].x + pipe_width < 0:
        pipes.pop(0)
        score += 1  # Score when passing a pipe

    # Collision detection
    bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius * 2, bird_radius * 2)
    for top_rect, bottom_rect in pipes:
        if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
            reset_game()

    # Ground and ceiling check
    if bird_y + bird_radius > SCREEN_HEIGHT or bird_y - bird_radius < 0:
        reset_game()

    # Draw everything
    screen.fill(BLUE)

    # Draw pipes
    for top_rect, bottom_rect in pipes:
        pygame.draw.rect(screen, GREEN, top_rect)
        pygame.draw.rect(screen, GREEN, bottom_rect)

    # Draw bird
    pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), bird_radius)

    # Draw ground
    pygame.draw.rect(screen, (0, 180, 0), (0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40))

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.update()
    clock.tick(30)

pygame.quit()
sys.exit()
