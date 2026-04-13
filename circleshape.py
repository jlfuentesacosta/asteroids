import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pass

    def update(self, dt):
        pass

    def collides_with(self, other):
        ownpos = self.position
        otherpos = other.position
        distance_centers = (ownpos.distance_squared_to(otherpos))**(1/2)
        sum_radii = self.radius + other.radius
        if distance_centers <= sum_radii:
            return True
        return False
