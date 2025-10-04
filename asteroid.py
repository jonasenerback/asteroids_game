import pygame
import random
from constants import ASTEROID_MIN_RADIUS

from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def split(self):
        print("Astroid Split")
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        # Respawn astroid
        spawn_angle = random.uniform(20,50)
        astroid1_velocity = self.velocity.rotate(spawn_angle)
        astrodi2_velocity = self.velocity.rotate(-spawn_angle)
        astroid_radius = self.radius - ASTEROID_MIN_RADIUS
        astroid1 = Asteroid(self.position[0], self.position[1], astroid_radius)
        astroid2 = Asteroid(self.position[0], self.position[1], astroid_radius)
        astroid1.velocity = astroid1_velocity * 1.2
        astroid2.velocity = astrodi2_velocity * 1.2
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt

