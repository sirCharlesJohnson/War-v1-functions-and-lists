import pygame
import random

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

# 1. Store ball's position, size, and speed
ball_x = WIDTH / 2
ball_y = HEIGHT / 2
ball_radius = 20
ball_dx = 4
ball_dy = 3

# 1. Left paddle setup (x, y, width, height)
paddle_width, paddle_height = 15, 100
paddle_speed = 6
left_paddle = pygame.Rect(30, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
# Right paddle setup
right_paddle = pygame.Rect(WIDTH - 30 - paddle_width, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)

WINNING_SCORE = 5
game_over = False
winner = ""
left_score = 0
right_score = 0
font = pygame.font.Font(None, 74)  # create once, before the loop


def reset_ball(direction):
    return WIDTH // 2, HEIGHT // 2, 4 * direction, random.choice([-3, 3])


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Read the keyboard every frame to move left_paddle
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left_paddle.y -= paddle_speed
        if keys[pygame.K_s]:
            left_paddle.y += paddle_speed
        if keys[pygame.K_UP]:
            right_paddle.y -= paddle_speed
        if keys[pygame.K_DOWN]:
            right_paddle.y += paddle_speed

        ball_x += ball_dx
        ball_y += ball_dy

        # Update ball position & bounce off top/bottom
        if ball_y - ball_radius <= 0 or ball_y + ball_radius >= HEIGHT:
            ball_dy *= -1

        ball_rect = pygame.Rect(
            ball_x - ball_radius,
            ball_y - ball_radius,
            ball_radius * 2,
            ball_radius * 2,
        )

        # Bounce off paddles (direction check prevents sticking)
        if ball_rect.colliderect(left_paddle) and ball_dx < 0:
            ball_dx *= -1
        if ball_rect.colliderect(right_paddle) and ball_dx > 0:
            ball_dx *= -1

        if ball_x + ball_radius < 0:
            right_score += 1
            if right_score >= WINNING_SCORE:
                winner = "Right player"
                game_over = True
            else:
                ball_x, ball_y, ball_dx, ball_dy = reset_ball(-1)
        elif ball_x - ball_radius >= WIDTH:
            left_score += 1
            if left_score >= WINNING_SCORE:
                winner = "Left player"
                game_over = True
            else:
                ball_x, ball_y, ball_dx, ball_dy = reset_ball(1)

    left_paddle.clamp_ip(screen.get_rect())
    right_paddle.clamp_ip(screen.get_rect())

    screen.fill((30, 30, 40))

    # 3. Clear screen, then draw ball
    left_text = font.render(str(left_score), True, (255, 255, 255))
    right_text = font.render(str(right_score), True, (255, 255, 255))
    screen.blit(left_text, (WIDTH // 4, 20))
    screen.blit(right_text, (WIDTH * 3 // 4, 20))

    pygame.draw.circle(screen, (255, 0, 0), (ball_x, ball_y), ball_radius)
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)

    if game_over:
        message = font.render(f"{winner} wins!", True, (255, 255, 255))
        screen.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
