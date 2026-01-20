from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        # Logic to split the asteroid into smaller, faster pieces flying in different directions
        self.kill()  # Remove the original asteroid
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            for _ in range(2):  # Create two smaller asteroids
                new_radius = self.radius - ASTEROID_MIN_RADIUS
                new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
                new_asteroid.velocity = self.velocity.rotate(angle) * 1.2  # Increase speed and change direction
                self.containers[0].add(new_asteroid)  # Add to the asteroids group
        return
        