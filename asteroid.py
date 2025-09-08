import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS  

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        if radius < ASTEROID_MIN_RADIUS or radius > ASTEROID_MAX_RADIUS:
            raise ValueError(f"Radius must be between {ASTEROID_MIN_RADIUS} and {ASTEROID_MAX_RADIUS}")
        super().__init__(x, y, radius)
        # Initialize asteroid-specific properties here

    def draw(self, screen):
        pygame.draw.circle(screen, (200, 200, 200), (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        # Update asteroid position based on velocity and time delta
        self.position += self.velocity * dt
        # Add boundary checks or other game logic as needed