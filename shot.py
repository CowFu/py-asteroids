import pygame

from circleshape import CircleShape
from constants import PLAYER_SHOT_SPEED, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, (200, 200, 200), (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        # Update asteroid position based on velocity and time delta
        self.position += self.velocity * dt
        # Add boundary checks or other game logic as needed