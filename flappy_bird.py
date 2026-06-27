import random
import pygame


WIDTH, HEIGHT = 400, 600
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)


def reset_pipe():
    pipe_height = random.randint(100, 350)
    return WIDTH, pipe_height


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Flappy Bird Clone")

    clock = pygame.time.Clock()
    running = True

    bird_x = 50
    bird_y = HEIGHT // 2
    bird_velocity = 0
    gravity = 0.5
    jump_strength = -8

    pipe_width = 70
    pipe_gap = 150
    pipe_x, pipe_height = reset_pipe()

    while running:
        clock.tick(60)
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = jump_strength

        bird_velocity += gravity
        bird_y += bird_velocity

        pipe_x -= 4
        if pipe_x < -pipe_width:
            pipe_x, pipe_height = reset_pipe()

        top_pipe = pygame.Rect(pipe_x, 0, pipe_width, pipe_height)
        bottom_pipe = pygame.Rect(pipe_x, pipe_height + pipe_gap, pipe_width, HEIGHT - (pipe_height + pipe_gap))
        bird_rect = pygame.Rect(bird_x, bird_y, 30, 30)

        if (
            bird_rect.colliderect(top_pipe)
            or bird_rect.colliderect(bottom_pipe)
            or bird_y < 0
            or bird_y + bird_rect.height > HEIGHT
        ):
            print("Game Over!")
            running = False

        pygame.draw.rect(screen, BLUE, bird_rect)
        pygame.draw.rect(screen, GREEN, top_pipe)
        pygame.draw.rect(screen, GREEN, bottom_pipe)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
