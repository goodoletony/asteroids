from pygame import draw, Vector2
from circleshape import  CircleShape
from constants import LINE_WIDTH, PLAYER_SHOOT_SPEED, SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen, width=LINE_WIDTH):
        draw.circle(screen, "white", self.position, SHOT_RADIUS)

    def update(self, dt):
        self.position += (self.velocity * dt)