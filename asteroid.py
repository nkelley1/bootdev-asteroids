import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        r_angle = random.uniform(20, 50)
        child_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1_velocity = self.velocity.rotate(r_angle) * 1.2
        asteroid2_velocity = self.velocity.rotate(r_angle * -1) * 1.2
        asteroid1 = Asteroid(self.position.x, self.position.y, child_asteroid_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, child_asteroid_radius)
        asteroid1.velocity = asteroid1_velocity
        asteroid2.velocity = asteroid2_velocity
