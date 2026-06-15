import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		x = self.position.x
		y = self.position.y
		radius = self.radius - ASTEROID_MIN_RADIUS
		angle = random.uniform(20, 50)
		first_asteroid = Asteroid(x, y, radius)
		first_asteroid.velocity = self.velocity.rotate(angle)*1.2
		second_asteroid = Asteroid(x, y, radius)
		second_asteroid.velocity = self.velocity.rotate(-angle)*1.2

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += (self.velocity * dt)
