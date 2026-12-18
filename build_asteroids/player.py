from circleshape import CircleShape
from constants import PLAYER_RADIUS


class Player(CircleShape):
    rotation: float

    def __init__(self, x: float, y: float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
