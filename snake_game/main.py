import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
GRID_SIZE = 20

# Colors
BLACK = (18, 18, 18)
GREEN = (0, 255, 100)
DARK_GREEN = (0, 180, 80)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)

# Display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Fonts
score_font = pygame.font.SysFont("Arial", 30)
game_over_font = pygame.font.SysFont("Arial", 60)
restart_font = pygame.font.SysFont("Arial", 30)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [
            [WIDTH // 2, HEIGHT // 2],
            [WIDTH // 2 - GRID_SIZE, HEIGHT // 2],
            [WIDTH // 2 - GRID_SIZE * 2, HEIGHT // 2],
        ]
        self.direction = "RIGHT"
        self.grow = False

    def move(self):
        head_x, head_y = self.body[0]

        if self.direction == "UP":
            head_y -= GRID_SIZE
        elif self.direction == "DOWN":
            head_y += GRID_SIZE
        elif self.direction == "LEFT":
            head_x -= GRID_SIZE
        elif self.direction == "RIGHT":
            head_x += GRID_SIZE

        new_head = [head_x, head_y]
        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def draw(self):
        for i, segment in enumerate(self.body):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(
                screen,
                color,
                (segment[0], segment[1], GRID_SIZE, GRID_SIZE),
                border_radius=4
            )

    def check_collision(self):
        head = self.body[0]

        # Wall collision
        if (
            head[0] < 0
            or head[0] >= WIDTH
            or head[1] < 0
            or head[1] >= HEIGHT
        ):
            return True

        # Self collision
        if head in self.body[1:]:
            return True

        return False


class Food:
    def __init__(self):
        self.position = self.generate()

    def generate(self):
        x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
        y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
        return [x, y]

    def draw(self):
        pygame.draw.rect(
            screen,
            RED,
            (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE),
            border_radius=6,
        )


def draw_score(score):
    text = score_font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def draw_grid():
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (0, y), (WIDTH, y))


def game_over_screen(score):
    while True:
        screen.fill(BLACK)

        game_over_text = game_over_font.render("GAME OVER", True, RED)
        score_text = score_font.render(
            f"Final Score: {score}", True, WHITE
        )
        restart_text = restart_font.render(
            "Press R to Restart or Q to Quit",
            True,
            YELLOW,
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - 100,
            ),
        )

        screen.blit(
            score_text,
            (
                WIDTH // 2 - score_text.get_width() // 2,
                HEIGHT // 2,
            ),
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 80,
            ),
        )

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True

                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def game():
    snake = Snake()
    food = Food()
    score = 0

    running = True

    while running:
        clock.tick(12)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if (
                    event.key == pygame.K_UP
                    and snake.direction != "DOWN"
                ):
                    snake.direction = "UP"

                elif (
                    event.key == pygame.K_DOWN
                    and snake.direction != "UP"
                ):
                    snake.direction = "DOWN"

                elif (
                    event.key == pygame.K_LEFT
                    and snake.direction != "RIGHT"
                ):
                    snake.direction = "LEFT"

                elif (
                    event.key == pygame.K_RIGHT
                    and snake.direction != "LEFT"
                ):
                    snake.direction = "RIGHT"

        snake.move()

        # Food collision
        if snake.body[0] == food.position:
            snake.grow = True
            score += 10

            while True:
                food.position = food.generate()
                if food.position not in snake.body:
                    break

        # Check game over
        if snake.check_collision():
            return score

        # Draw
        screen.fill(BLACK)

        draw_grid()
        snake.draw()
        food.draw()
        draw_score(score)

        pygame.display.update()


def main():
    while True:
        final_score = game()
        game_over_screen(final_score)


if __name__ == "__main__":
    main()