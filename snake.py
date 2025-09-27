import random
from typing import List, Tuple
import pygame
import math
import sys
from enum import Enum

pygame.init()

# Screen, 4:3
WIDTH, HEIGHT, SCALE = 100, 75, 4

# Define your logical "pixel grid"
LOGICAL_RES = (WIDTH, HEIGHT)

# Create surfaces
window = pygame.display.set_mode((LOGICAL_RES[0] * SCALE, LOGICAL_RES[1] * SCALE))
surface = pygame.Surface(LOGICAL_RES)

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
        return (self.x, self.y, self.width, self.width)

    def get_body(self):
        return self.body

    def eat(self):
        self.length += 1
        self.speed += 1

    def move(self):
        if self.direction == Direction.NORTH:
            self.y -= self.speed
        elif self.direction == Direction.SOUTH:
            self.y += self.speed
        elif self.direction == Direction.EAST:
            self.x += self.speed
        elif self.direction == Direction.WEST:
            self.x -= self.speed

        if self.x > WIDTH - 1:
            self.x = 0
        elif self.x <= 0:
            self.x = WIDTH - 1

        if self.y > HEIGHT - 1:
            self.y = 0
        elif self.y <= 0:
            self.y = HEIGHT - 1

        self.body.append((self.x, self.y))
        if len(self.body) > self.length:
            self.body.pop(0)

        print(f"snake: {self.x}, {self.y}, {self.width}, {self.width}")

    def bitten(self):
        teeth = (self.x, self.y)
        if teeth in self.body[:-1]:
            print("BITTEN")
            return True
        return False

    def draw(self, surface):
        for b in self.body:
            x, y = b
            pygame.draw.rect(surface, (255, 0, 0), (x, y, 5, 5))  # 5x5 "pixels"


class Food:
    def __init__(self, invalid_positions: List[Tuple[int, int]], width: int = 10):
        while True:
            x = random.randint(width // 2, WIDTH - (width // 2))
            y = random.randint(width // 2, HEIGHT - (width // 2))

            pos = (x, y)

            if pos not in invalid_positions:
                break

        self.x = x
        self.y = y
        self.width = width

    def draw(self, surface):
        r = pygame.Rect(self.x, self.y, self.width, self.width)
        pygame.draw.rect(surface, Colour.GREEN.value, r)

        print(f"food: {self.x}, {self.y}, {self.width}, {self.width}")

    def eaten(self, teeth):
        def rects_intersect(r1, r2):
            x1, y1, w1, h1 = r1
            x2, y2, w2, h2 = r2

            return not (
                x1 + w1 <= x2 or x2 + w2 <= x1 or y1 + h1 <= y2 or y2 + h2 <= y1
            )

        me = (self.x, self.y, self.width, self.width)
        if rects_intersect(me, teeth):
            print("EATEN")
            return True
        return False


# make a snake
snake = Snake(Direction.NORTH, length=5, width=5, speed=5)
snake.create_body()

food = Food(snake.get_body(), width=5)

# Game loop
while True:
    surface.fill((0, 0, 0))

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
    snake.draw(surface)

    # num num num
    food.draw(surface)

    if food.eaten(snake_head):
        food = Food(snake_body, width=5)

    if snake.bitten():
        surface.fill(Colour.BLACK.value)
        text = font.render("YOU DIED", True, Colour.RED.value)
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        surface.blit(text, rect)

        subtext = pygame.font.SysFont("Arial", 32).render(
            "Press any key to restart", True, (255, 255, 255)
        )
        subrect = subtext.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80))
        surface.blit(subtext, subrect)

    # scale up
    scaled = pygame.transform.scale(surface, window.get_size())
    window.blit(scaled, (0, 0))
    pygame.display.flip()
    clock.tick(5)
