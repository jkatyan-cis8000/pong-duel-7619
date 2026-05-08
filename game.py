import pygame
from paddle import Paddle
from ball import Ball
from score import Score

class Game:
    def __init__(self):
        self.paddle1 = Paddle(10, 200)
        self.paddle2 = Paddle(780, 200)
        self.ball = Ball()
        self.score = Score()
        self.running = True

    def update(self):
        self.ball.move()
        self.ball.check_wall_collision()
        self.ball.check_paddle_collision(self.paddle1, self.paddle2)
        
        if self.ball.check_score():
            winner = self.score.check_winner()
            if winner:
                self.running = False
            self.ball.reset()

    def draw(self, screen):
        screen.fill((0, 0, 0))
        self.paddle1.draw(screen)
        self.paddle2.draw(screen)
        self.ball.draw(screen)

    def handle_input(self, keys):
        self.paddle1.move(keys, pygame.K_w, pygame.K_s)
        self.paddle2.move(keys, pygame.K_UP, pygame.K_DOWN)

    def get_scores(self):
        return self.score.get_scores()
