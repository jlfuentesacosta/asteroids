import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        asteroidpos = self.position
        radius = self.radius
        pygame.draw.circle(screen, "white", asteroidpos, radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        old_radius = self.radius
        if old_radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle_split = random.uniform(20, 50)
            split1 = self.velocity.rotate(angle_split)
            split2 = self.velocity.rotate(-angle_split)
            new_radius = old_radius - ASTEROID_MIN_RADIUS
            new_ast1 = Asteroid(self.position[0], self.position[1], new_radius)
            new_ast1.velocity = split1 * 1.2
            new_ast2 = Asteroid(self.position[0], self.position[1], new_radius)
            new_ast2.velocity = split2 * 1.2



