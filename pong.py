import pygame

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

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Read the keyboard every frame to move left_paddle
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left_paddle.y -= paddle_speed
    if keys[pygame.K_s]:
        left_paddle.y += paddle_speed
    if keys[pygame.K_UP]:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN]:
        right_paddle.y += paddle_speed

    # Keep both paddles inside the screen
    left_paddle.clamp_ip(screen.get_rect())
    right_paddle.clamp_ip(screen.get_rect())

    # Update ball position & bounce off top/bottom
    ball_x += ball_dx
    ball_y += ball_dy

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

    # 3. Clear screen, then draw ball
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), (ball_x, ball_y), ball_radius)
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.display.flip()
    clock.tick(60)



pygame.quit()
