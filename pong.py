from pathlib import Path
import random
import pygame

WIDTH, HEIGHT = 800, 500
WINNING_SCORE = 5
SERVE_DELAY_FRAMES = 30
BG_COLOR = (25, 65, 135)
DASH_COLOR = (120, 120, 140)
BALL_COLOR = (255, 0, 0)
PADDLE_COLOR = (255, 255, 255)
TEXT_COLOR = (255, 255, 255)
HINT_COLOR = (200, 200, 200)
ASSETS = Path(__file__).resolve().parent / "assets"


class SoundBank:
    def __init__(self, assets_dir: Path) -> None:
        self.muted: bool = False
        self.sounds: dict[str, pygame.mixer.Sound] = {
            "bounce": pygame.mixer.Sound(assets_dir / "bounce.wav"),
            "score": pygame.mixer.Sound(assets_dir / "score.wav"),
            "wall": pygame.mixer.Sound(assets_dir / "wall.wav"),
            "win": pygame.mixer.Sound(assets_dir / "win.wav"),
        }
        self.sounds["bounce"].set_volume(0.5)
        self.sounds["score"].set_volume(0.6)
        self.sounds["wall"].set_volume(0.3)
        self.sounds["win"].set_volume(0.6)

    def toggle_mute(self) -> None:
        self.muted = not self.muted

    def play(self, name: str) -> None:
        if not self.muted:
            self.sounds[name].play()


class Paddle:
    def __init__(self, x: int, up_key: int, down_key: int) -> None:
        self.width: int = 15
        self.height: int = 100
        self.speed: int = 6
        self.up_key: int = up_key
        self.down_key: int = down_key
        self.rect: pygame.Rect = pygame.Rect(x, 0, self.width, self.height)
        self.reset()

    def reset(self) -> None:
        self.rect.centery = HEIGHT // 2

    def update(self, keys: pygame.key.ScancodeWrapper, bounds: pygame.Rect) -> None:
        if keys[self.up_key]:
            self.rect.y -= self.speed
        if keys[self.down_key]:
            self.rect.y += self.speed
        self.rect.clamp_ip(bounds)

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, PADDLE_COLOR, self.rect)


class Ball:
    def __init__(self, radius: int = 20, max_dy: float = 6.0) -> None:
        self.radius: int = radius
        self.max_dy: float = max_dy
        self.x: float = WIDTH / 2
        self.y: float = HEIGHT / 2
        self.dx: float = 4.0
        self.dy: float = 3.0
        self.serve_timer: int = SERVE_DELAY_FRAMES
        self.reset(random.choice([-1, 1]))

    def reset(self, direction: int) -> None:
        self.x = WIDTH / 2
        self.y = HEIGHT / 2
        self.dx = 4.0 * direction
        self.dy = float(random.choice([-3, 3]))
        self.serve_timer = SERVE_DELAY_FRAMES

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2,
        )

    def _angled_dy(self, paddle: Paddle) -> float:
        offset = (self.y - paddle.rect.centery) / (paddle.rect.height / 2)
        offset = max(-1.0, min(1.0, offset))
        return offset * self.max_dy

    def update(self, left_pad: Paddle, right_pad: Paddle, sounds: SoundBank) -> None:
        if self.serve_timer > 0:
            self.serve_timer -= 1
            return

        self.x += self.dx
        self.y += self.dy

        if self.y - self.radius <= 0 and self.dy < 0:
            self.dy *= -1
            sounds.play("wall")
        elif self.y + self.radius >= HEIGHT and self.dy > 0:
            self.dy *= -1
            sounds.play("wall")

        hitbox = self.rect
        if hitbox.colliderect(left_pad.rect) and self.dx < 0:
            self.dx *= -1
            self.dy = self._angled_dy(left_pad)
            sounds.play("bounce")
        if hitbox.colliderect(right_pad.rect) and self.dx > 0:
            self.dx *= -1
            self.dy = self._angled_dy(right_pad)
            sounds.play("bounce")

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(surface, BALL_COLOR, (int(self.x), int(self.y)), self.radius)


def reset_match(left_pad: Paddle, right_pad: Paddle, game_ball: Ball) -> tuple[int, int, bool, str]:
    left_pad.reset()
    right_pad.reset()
    game_ball.reset(random.choice([-1, 1]))
    return 0, 0, False, ""


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pong")
    clock = pygame.time.Clock()
    bounds = screen.get_rect()

    font = pygame.font.Font(None, 74)
    small_font = pygame.font.Font(None, 36)

    sounds = SoundBank(ASSETS)
    left_paddle = Paddle(30, pygame.K_w, pygame.K_s)
    right_paddle = Paddle(WIDTH - 30 - 15, pygame.K_UP, pygame.K_DOWN)
    ball = Ball()

    left_score, right_score, game_over, winner = reset_match(left_paddle, right_paddle, ball)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    sounds.toggle_mute()
                elif event.key == pygame.K_SPACE and game_over:
                    left_score, right_score, game_over, winner = reset_match(
                        left_paddle, right_paddle, ball
                    )

        if not game_over:
            keys = pygame.key.get_pressed()
            left_paddle.update(keys, bounds)
            right_paddle.update(keys, bounds)
            ball.update(left_paddle, right_paddle, sounds)

            if ball.x + ball.radius < 0:
                right_score += 1
                if right_score >= WINNING_SCORE:
                    winner = "Right player"
                    game_over = True
                    sounds.play("win")
                else:
                    sounds.play("score")
                    ball.reset(1)
            elif ball.x - ball.radius >= WIDTH:
                left_score += 1
                if left_score >= WINNING_SCORE:
                    winner = "Left player"
                    game_over = True
                    sounds.play("win")
                else:
                    sounds.play("score")
                    ball.reset(-1)

        screen.fill(BG_COLOR)

        for y in range(0, HEIGHT, 30):
            pygame.draw.rect(screen, DASH_COLOR, (WIDTH // 2 - 2, y, 4, 15))

        left_text = font.render(str(left_score), True, TEXT_COLOR)
        right_text = font.render(str(right_score), True, TEXT_COLOR)
        screen.blit(left_text, (WIDTH // 4, 20))
        screen.blit(right_text, (WIDTH * 3 // 4, 20))

        mute_label = "Sound: OFF (M)" if sounds.muted else "Sound: ON (M)"
        mute_text = small_font.render(mute_label, True, HINT_COLOR)
        screen.blit(mute_text, mute_text.get_rect(midbottom=(WIDTH // 2, HEIGHT - 12)))

        ball.draw(screen)
        left_paddle.draw(screen)
        right_paddle.draw(screen)

        if game_over:
            message = font.render(f"{winner} wins!", True, TEXT_COLOR)
            hint = small_font.render("Press Space to play again", True, HINT_COLOR)
            screen.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
            screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()

