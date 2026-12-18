from typing import override

import pygame

from circleshape import CircleShape
from constants import ASTEROID_COLOR, LINE_WIDTH


class Asteroid(CircleShape):
    position: pygame.Vector2

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    @override
    def draw(self, screen: pygame.Surface) -> None:
        _ = pygame.draw.circle(
            screen, ASTEROID_COLOR, self.position, self.radius, LINE_WIDTH
        )

    @override
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
