from typing import override

import pygame

from circleshape import CircleShape
from constants import SHOT_COLOR, SHOT_RADIUS, LINE_WIDTH


class Shot(CircleShape):
    position: pygame.Vector2

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    @override
    def draw(self, screen: pygame.Surface) -> None:
        _ = pygame.draw.circle(
            screen, SHOT_COLOR, self.position, self.radius, LINE_WIDTH
        )

    @override
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
