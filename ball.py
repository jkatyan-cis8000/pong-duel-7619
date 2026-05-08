import random


class Ball:
    def __init__(self, x, y, radius, color, speed):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.dx = 0
        self.dy = 0
        self.speed = speed

    def update(self, screen_height):
        self.x += self.dx
        self.y += self.dy

        if self.y - self.radius <= 0 or self.y + self.radius >= screen_height:
            self.dy *= -1

    def reset(self, screen_width, screen_height):
        self.x = screen_width // 2
        self.y = screen_height // 2

        direction = random.choice([-1, 1])
        self.dx = self.speed * direction
        self.dy = self.speed * direction

    def draw(self, screen):
        import pygame
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def get_rect(self):
        return (self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
