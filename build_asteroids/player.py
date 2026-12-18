from typing import override

import pygame

from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_COLOR,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot


class Player(CircleShape):
    position: pygame.Vector2
    rotation: float
    shoot_timer: float

    def __init__(self, x: float, y: float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def move(self, del_time: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotation_vector = unit_vector.rotate(self.rotation)
        directional_speed_vector = rotation_vector * PLAYER_SPEED * del_time
        self.position += directional_speed_vector

    def rotate(self, del_time: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * del_time

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return

        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    @override
    def draw(self, screen: pygame.Surface) -> None: _ = pygame.draw.polygon(screen, PLAYER_COLOR, self.triangle(), LINE_WIDTH)
    @override
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        self.shoot_timer -= dt
