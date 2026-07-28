from abc import ABC, abstractmethod
from .creature import Flameling, Pyrodon, Aquabub, Torragon, Creature

class CreatureFactory(ABC):
    def __init__(self) -> None:
        super().__init__()


    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class FlameFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()


    def create_base(self) -> Flameling:
        return Flameling()


    def create_evolved(self) -> Pyrodon:
        return Pyrodon()


class AquaFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()


    def create_base(self) -> Aquabub:
        return Aquabub()


    def create_evolved(self) -> Torragon:
        return Torragon()