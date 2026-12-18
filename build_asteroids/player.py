from typing import override

import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_COLOR, PLAYER_RADIUS


class Player(CircleShape):
    rotation: float

    def __init__(self, x: float, y: float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    @override
    def draw(self, screen: pygame.Surface) -> None:
        _ = pygame.draw.polygon(
            screen,
            PLAYER_COLOR,
            self.triangle(),
            LINE_WIDTH
        )
