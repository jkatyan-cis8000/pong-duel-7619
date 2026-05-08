import pygame

from paddle import Paddle
from ball import Ball
from score import Score


class GameController:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        paddle_speed = 5
        ball_speed = 4
        
        self.paddle1 = Paddle(20, screen_height // 2 - 50, 10, 100, (255, 255, 255), paddle_speed, screen_height)
        self.paddle2 = Paddle(screen_width - 30, screen_height // 2 - 50, 10, 100, (255, 255, 255), paddle_speed, screen_height)
        
        self.ball = Ball(screen_width // 2, screen_height // 2, 10, (255, 255, 255), ball_speed)
        self.ball.reset(screen_width, screen_height)
        
        self.score = Score()
        
        self.game_over = False

    def update(self):
        if self.game_over:
            return

        keys = pygame.key.get_pressed()
        self.paddle1.update(keys[pygame.K_w], keys[pygame.K_s])
        self.paddle2.update(keys[pygame.K_UP], keys[pygame.K_DOWN])
        
        self.ball.update(self.screen_height)
        
        if self.check_ball_paddle_collision(self.paddle1):
            self.ball.dx = abs(self.ball.dx)
        if self.check_ball_paddle_collision(self.paddle2):
            self.ball.dx = -abs(self.ball.dx)
        
        if self.ball.x < 0:
            self.score.increment(2)
            self.ball.reset(self.screen_width, self.screen_height)
        elif self.ball.x > self.screen_width:
            self.score.increment(1)
            self.ball.reset(self.screen_width, self.screen_height)
        
        winner = self.score.check_winner()
        if winner:
            self.game_over = True

    def check_ball_paddle_collision(self, paddle):
        ball_rect = self.ball.get_rect()
        paddle_rect = paddle.get_rect()
        
        return (
            ball_rect[0] < paddle_rect[0] + paddle_rect[2] and
            ball_rect[0] + ball_rect[2] > paddle_rect[0] and
            ball_rect[1] < paddle_rect[1] + paddle_rect[3] and
            ball_rect[1] + ball_rect[3] > paddle_rect[1]
        )

    def draw(self, screen):
        screen.fill((0, 0, 0))
        
        self.paddle1.draw(screen)
        self.paddle2.draw(screen)
        self.ball.draw(screen)
        
        self.draw_score(screen)
        
        if self.game_over:
            self.draw_game_over(screen)

    def draw_score(self, screen):
        font = pygame.font.Font(None, 74)
        score_text = font.render(f"{self.score.player1_score}  {self.score.player2_score}", True, (255, 255, 255))
        screen.blit(score_text, (self.screen_width // 2 - score_text.get_width() // 2, 20))

    def draw_game_over(self, screen):
        font = pygame.font.Font(None, 74)
        winner = self.score.check_winner()
        text = f"Player {winner} Wins!" if winner else "Game Over"
        game_over_text = font.render(text, True, (255, 255, 255))
        screen.blit(game_over_text, (self.screen_width // 2 - game_over_text.get_width() // 2, self.screen_height // 2 - 50))
        
        restart_font = pygame.font.Font(None, 36)
        restart_text = restart_font.render("Press R to restart or Q to quit", True, (255, 255, 255))
        screen.blit(restart_text, (self.screen_width // 2 - restart_text.get_width() // 2, self.screen_height // 2 + 50))

    def reset_game(self):
        self.ball.reset(self.screen_width, self.screen_height)
        self.score.reset()
        self.game_over = False
