"""PR 1: common implementation and three behaviors. No rendering code here."""
from gridworld.s4.contracts import Position, RandomSource, WorldView
from gridworld.contracts import EntityState
from abc import abstractmethod, ABC

class BaseEnemy(ABC):
    kind = "enemy"
    appearance = "enemy" #à voir si on garde ça ou pas

    def __init__(self, id: str, x: int, y: int):
        self.id = id
        self.x = x
        self.y = y

    def get_position(self) -> Position:
        return (self.x, self.y)
    
    def to_state(self) -> EntityState:
        d = dict(kind=self.kind, id=self.id, x=self.x, y=self.y, appearance=self.appearance)
        return EntityState(**d)

    
    @abstractmethod
    def update(self, world: WorldView, rng: RandomSource) -> None:
        pass

class HorizontalEnemy(BaseEnemy):
    appearance = "enemy.horizontal"

    def __init__(self, id: str, x: int, y: int):
        super().__init__(id, x, y)
        self.direction = 1

    def update(self, world: WorldView, rng: RandomSource) -> None:
        if world.can_enter(self.id, self.x + self.direction, self.y):
            self.x += self.direction
        else:
            self.direction *= -1


class VerticalEnemy(BaseEnemy):
    appearance = "enemy.vertical"

    def __init__(self, id: str, x: int, y: int):
        super().__init__(id, x, y)
        self.direction = 1

    def update(self, world: WorldView, rng: RandomSource) -> None:
        if world.can_enter(self.id, self.x, self.y + self.direction):
            self.y += self.direction
        else:
            self.direction *= -1


class ChaserEnemy(BaseEnemy):
    appearance = "enemy.chaser"

    def __init__(self, id: str, x: int, y: int,key: str):
        super().__init__(id, x, y)
        self.key = key


    def update(self, world: WorldView, rng: RandomSource) -> None:
        px, py = world.get_player_position()
        distance = abs(self.x - px) + abs(self.y - py)
        for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
            nx, ny = self.x + dx, self.y + dy
            if abs(nx - px) + abs(ny - py) < distance and world.can_enter(self.key, nx, ny):
                self.x = nx
                self.y = ny
                break