class Paddle:
    def __init__(self, x, y, width, height, color, speed, max_y):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.speed = speed
        self.max_y = max_y

    def update(self, up):
        if up:
            self.y -= self.speed
        else:
            self.y += self.speed
        
        self.y = max(0, min(self.y, self.max_y - self.height))

    def draw(self, screen):
        screen.fill(self.color, (self.x, self.y, self.width, self.height))

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)
