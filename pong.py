import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 500
WINNING_SCORE = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

ball_radius = 20
paddle_width, paddle_height = 15, 100
paddle_speed = 6
start_y = HEIGHT // 2 - paddle_height // 2

left_paddle = pygame.Rect(30, start_y, paddle_width, paddle_height)
right_paddle = pygame.Rect(WIDTH - 30 - paddle_width, start_y, paddle_width, paddle_height)

font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 36)


def reset_ball(direction: int) -> tuple[int, int, int, int]:
    return WIDTH // 2, HEIGHT // 2, 4 * direction, random.choice([-3, 3])


def reset_game(left_pad: pygame.Rect, right_pad: pygame.Rect) -> dict:
    ball_x, ball_y, ball_dx, ball_dy = reset_ball(random.choice([-1, 1]))
    left_pad.y = start_y
    right_pad.y = start_y
    return {
        "ball_x": ball_x,
        "ball_y": ball_y,
        "ball_dx": ball_dx,
        "ball_dy": ball_dy,
        "left_score": 0,
        "right_score": 0,
        "game_over": False,
        "winner": "",
    }


state = reset_game(left_paddle, right_paddle)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and state["game_over"]:
            state = reset_game(left_paddle, right_paddle)

    if not state["game_over"]:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left_paddle.y -= paddle_speed
        if keys[pygame.K_s]:
            left_paddle.y += paddle_speed
        if keys[pygame.K_UP]:
            right_paddle.y -= paddle_speed
        if keys[pygame.K_DOWN]:
            right_paddle.y += paddle_speed

        state["ball_x"] += state["ball_dx"]
        state["ball_y"] += state["ball_dy"]

        if state["ball_y"] - ball_radius <= 0 or state["ball_y"] + ball_radius >= HEIGHT:
            state["ball_dy"] *= -1

        ball_rect = pygame.Rect(
            state["ball_x"] - ball_radius,
            state["ball_y"] - ball_radius,
            ball_radius * 2,
            ball_radius * 2,
        )

        if ball_rect.colliderect(left_paddle) and state["ball_dx"] < 0:
            state["ball_dx"] *= -1
        if ball_rect.colliderect(right_paddle) and state["ball_dx"] > 0:
            state["ball_dx"] *= -1

        if state["ball_x"] + ball_radius < 0:
            state["right_score"] += 1
            if state["right_score"] >= WINNING_SCORE:
                state["winner"] = "Right player"
                state["game_over"] = True
            else:
                state["ball_x"], state["ball_y"], state["ball_dx"], state["ball_dy"] = reset_ball(-1)
        elif state["ball_x"] - ball_radius >= WIDTH:
            state["left_score"] += 1
            if state["left_score"] >= WINNING_SCORE:
                state["winner"] = "Left player"
                state["game_over"] = True
            else:
                state["ball_x"], state["ball_y"], state["ball_dx"], state["ball_dy"] = reset_ball(1)

    left_paddle.clamp_ip(screen.get_rect())
    right_paddle.clamp_ip(screen.get_rect())

    screen.fill((15, 30, 65))

    left_text = font.render(str(state["left_score"]), True, (255, 255, 255))
    right_text = font.render(str(state["right_score"]), True, (255, 255, 255))
    screen.blit(left_text, (WIDTH // 4, 20))
    screen.blit(right_text, (WIDTH * 3 // 4, 20))

    pygame.draw.circle(screen, (255, 0, 0), (state["ball_x"], state["ball_y"]), ball_radius)
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)

    if state["game_over"]:
        message = font.render(f"{state['winner']} wins!", True, (255, 255, 255))
        hint = small_font.render("Press Space to play again", True, (200, 200, 200))
        screen.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
        screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
