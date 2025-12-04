import pygame
import random
from constants import LINE_WIDTH , ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from circleshape import CircleShape
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):    
        pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity*dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        x = random.uniform(20, 50)
        new_direction = self.velocity.rotate(x)
        new_direction2 = self.velocity.rotate(-x)
        radius = self.radius - ASTEROID_MIN_RADIUS
        a = Asteroid(self.position.x, self.position.y, radius)
        a.velocity = new_direction * 1.2
        b = Asteroid(self.position.x, self.position.y, radius)
        b.velocity = new_direction2 * 1.2