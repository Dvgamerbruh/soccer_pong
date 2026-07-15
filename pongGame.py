import sys
import pygame

# 1. Initialize pygame-ce
pygame.init()

# 2. Game Constants
SCREEN_WIDTH = 1366
SCREEN_HEIGHT = 768
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (255, 0, 0)


# 3. Setup Window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("pygame-ce Template")

# Clock
clock = pygame.Clock()

# 4. Example Player Variables
right_paddle_rect = pygame.Rect(1300, 384, 10, 150)
ball_rect = pygame.Rect(683, 384, 10, 10)
ball_image = pygame.image.load("ball_image.png")
ball_image = pygame.transform.scale(ball_image, (30, 30))
goal_image = pygame.image.load("goal.png")
#goal_image = pygame.transform.scale(goal_image, (60, 180))
left_paddle_rect = goal_image.get_rect(topleft=(10,150))
# 5. Main Loop
running = True

while running:
    # Delta Time
    #dt = clock.tick(FPS) / 1000

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # Keyboard Input
    keys = pygame.key.get_pressed()
    



    # Drawing
    screen.fill(BLACK)
    #pygame.draw.rect(screen, WHITE, right_paddle_rect)
    pygame.draw.rect(screen, WHITE,left_paddle_rect)
    pygame.draw.circle(screen, WHITE, ball_rect.center, 10, 10)
    screen.blit(ball_image, (683, 384))
    screen.blit(goal_image, left_paddle_rect)
    
    # Update Display
    pygame.display.flip()

# 6. Quit
pygame.quit()
sys.exit()