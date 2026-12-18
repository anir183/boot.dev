import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import BG_COLOR, FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    _ = pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    clock = pygame.time.Clock()
    del_time = 0.0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatables = pygame.sprite.Group()  # pyright: ignore[reportUnknownVariableType]
    drawables = pygame.sprite.Group()  # pyright: ignore[reportUnknownVariableType]
    asteroids = pygame.sprite.Group()  # pyright: ignore[reportUnknownVariableType]
    shots = pygame.sprite.Group()  # pyright: ignore[reportUnknownVariableType]

    Player.containers = (updatables, drawables)
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = updatables
    Shot.containers = (shots, updatables, drawables)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    _ = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    return
                case _:
                    pass

        updatables.update(del_time)

        for asteroid in asteroids:  # pyright: ignore[reportUnknownVariableType]
            if asteroid.collides_with(player):  # pyright: ignore[reportUnknownMemberType]
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:  # pyright: ignore[reportUnknownVariableType]
                if asteroid.collides_with(shot):  # pyright: ignore[reportUnknownMemberType]
                    log_event("asteroid_shot")
                    shot.kill()  # pyright: ignore[reportUnknownMemberType]
                    asteroid.split()  # pyright: ignore[reportUnknownMemberType]

        _ = screen.fill(BG_COLOR)
        for drawable in drawables:  # pyright: ignore[reportUnknownVariableType]
            drawable.draw(screen)  # pyright: ignore[reportUnknownMemberType]

        pygame.display.flip()

        del_time = clock.tick(FPS) / 1000
        _ = del_time


if __name__ == "__main__":
    main()
