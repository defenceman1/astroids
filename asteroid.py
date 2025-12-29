import random
from turtle import position

import pygame

import circleshape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid"
        log_event("asteroid_split")
        ang = random.uniform(20, 50)
        first_vec = self.velocity.rotate(ang)
        second_vec = self.velocity.rotate(-ang)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        print(self.position)
        first_asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        second_asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        first_asteroid.velocity = first_vec * 1.2
        second_asteroid.velocity = second_vec * 1.2
