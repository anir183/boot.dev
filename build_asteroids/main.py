import pygame

from constants import BG_COLOR, FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    _ = pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    clock = pygame.time.Clock()
    del_time = 0.0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        log_state()
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    return
                case _:
                    pass

        _ = screen.fill(BG_COLOR)
        pygame.display.flip()

        del_time = clock.tick(FPS) / 1000


if __name__ == "__main__":
    main()
