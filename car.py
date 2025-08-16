import pygame
import random

# Initialize Pygame
pygame.init()

# Set up the game window
window_width = 800
window_height = 600
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Car Racing Game")

# Define colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# Define car dimensions
car_width = 73
car_height = 82

# Load car image
car_image = pygame.image.load("car.jpg")

# Define game clock
clock = pygame.time.Clock()

# Define car position and speed
car_x = window_width * 0.45
car_y = window_height * 0.8
car_speed = 0

# Define obstacle dimensions and speed
obstacle_width = 100
obstacle_height = 100
obstacle_x = random.randrange(0, window_width - obstacle_width)
obstacle_y = -600
obstacle_speed = 7

# Function to display the car
def display_car(x, y):
    window.blit(car_image, (x, y))

# Function to display obstacles
def display_obstacle(x, y):
    pygame.draw.rect(window, red, (x, y, obstacle_width, obstacle_height))

# Game loop
game_over = False

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

        # Control car movement
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                car_speed = -5
            if event.key == pygame.K_RIGHT:
                car_speed = 5

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                car_speed = 0

    # Move the car
    car_x += car_speed

    # Update the display
    window.fill(white)
    display_car(car_x, car_y)
    display_obstacle(obstacle_x, obstacle_y)

    # Update obstacle position
    obstacle_y += obstacle_speed

    # Check for collision
    if car_x > window_width - car_width or car_x < 0:
        game_over = True

    if obstacle_y > window_height:
        obstacle_y = 0 - obstacle_height
        obstacle_x = random.randrange(0, window_width - obstacle_width)

    if car_y < obstacle_y + obstacle_height:
        if car_x > obstacle_x and car_x < obstacle_x + obstacle_width or car_x + car_width > obstacle_x and car_x + car_width < obstacle_x + obstacle_width:
            game_over = True


    pygame.display.update()
    clock.tick(60)

# Quit the game
pygame.quit()