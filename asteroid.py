import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # Initialize asteroid-specific properties here

    def draw(self, screen):
        pygame.draw.circle(screen, (200, 200, 200), (int(
            self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        # Update asteroid position based on velocity and time delta
        self.position += self.velocity * dt
        # Add boundary checks or other game logic as needed

    def split(self):
        # Logic to split the asteroid into smaller pieces
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            split_angle = random.uniform(20, 50)
            asteroid = Asteroid(self.position.x, self.position.y,
                                self.radius - ASTEROID_MIN_RADIUS)
            asteroid.velocity = self.velocity.rotate(split_angle)
            asteroid = Asteroid(self.position.x, self.position.y,
                                self.radius - ASTEROID_MIN_RADIUS)
            asteroid.velocity = self.velocity.rotate(-split_angle)
        else:
            return
