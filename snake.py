import random
from typing import List, Tuple
import pygame
import math
import sys
from enum import Enum

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
font = pygame.font.SysFont("Arial", 64, bold=True)
clock = pygame.time.Clock()


class Colour(Enum):
    WHITE = (255, 255, 255)
    RED = (200, 0, 0)
    GREEN = (0, 200, 0)
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)


class Direction(Enum):
    NORTH = 0
    SOUTH = 1
    EAST = 2
    WEST = 3


class Snake:
    def __init__(
        self,
        direction: Direction,
        colour=Colour.BLACK.value,
        speed: int = 1,
        length: int = 3,
        width: int = 10,
    ):
        self.direction = direction
        self.colour = colour
        self.speed = speed
        self.length = length
        self.width = width

        self.x: int = int(WIDTH / 2)
        self.y: int = int(HEIGHT / 2)

        # create initial body
        self.body: List[Tuple[int, int]] = []
        self.create_body()

    def create_body(self):
        for _ in range(0, self.length):
            self.move()

    def get_position(self):
        return (self.x, self.y)

    def get_body(self):
        return self.body

    def move(self):
        if self.direction == Direction.NORTH:
            self.y += self.speed
        elif self.direction == Direction.SOUTH:
            self.y -= self.speed
        elif self.direction == Direction.EAST:
            self.x += self.speed
        elif self.direction == Direction.WEST:
            self.x -= self.speed

        self.body.append((self.x, self.y))

    def bitten(self):
        teeth = (self.x, self.y)
        if teeth in self.body[:-1]:
            return True
        return False

    def draw(self, screen):
        for b in self.body:
            x, y = b
            r = pygame.Rect(x, y, self.width, self.width)
            pygame.draw.rect(screen, self.colour, r)


class Food:
    def __init__(self, invalid_positions: List[Tuple[int, int]], width: int = 10):
        while True:
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)

            pos = (x, y)

            if pos not in invalid_positions:
                break

        self.x = x
        self.y = y
        self.width = width

    def draw(self, screen):
        r = pygame.Rect(self.x, self.y, self.width, self.width)
        pygame.draw.rect(screen, Colour.GREEN.value, r)

    def eaten(self, teeth):
        me = (self.x, self.y)
        if teeth == me:
            return True
        return False


# make a snake
snake = Snake(Direction.NORTH)
snake.create_body()

food = Food(snake.get_body())

# Game loop
while True:
    screen.fill(Colour.WHITE.value)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # update snake direction
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        snake.direction = Direction.WEST
    if keys[pygame.K_RIGHT]:
        snake.direction = Direction.EAST
    if keys[pygame.K_UP]:
        snake.direction = Direction.NORTH
    if keys[pygame.K_DOWN]:
        snake.direction = Direction.SOUTH

    # move the snake
    snake.move()

    snake_head = snake.get_position()
    snake_body = snake.get_body()

    # shows yur snake
    snake.draw(screen)

    # num num num
    food.draw(screen)

    if food.eaten(snake_head):
        food = Food(snake_body)

    if snake.bitten():
        screen.fill(Colour.BLACK.value)
        text = font.render("YOU DIED", True, Colour.RED.value)
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, rect)

        subtext = pygame.font.SysFont("Arial", 32).render(
            "Press any key to restart", True, (255, 255, 255)
        )
        subrect = subtext.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80))
        screen.blit(subtext, subrect)

    pygame.display.flip()
    clock.tick(60)
