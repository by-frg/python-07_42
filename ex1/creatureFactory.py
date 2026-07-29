from abc import ABC, abstractmethod
from . import creature


class CreatureFactory(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def create_base(self) -> creature.Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> creature.Creature:
        pass


class FlameFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> creature.Flameling:
        return creature.Flameling()

    def create_evolved(self) -> creature.Pyrodon:
        return creature.Pyrodon()


class AquaFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> creature.Aquabub:
        return creature.Aquabub()

    def create_evolved(self) -> creature.Torragon:
        return creature.Torragon()


class HealingCreatureFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> creature.Sproutling:
        return creature.Sproutling()

    def create_evolved(self) -> creature.Bloomelle:
        return creature.Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> creature.Shiftling:
        return creature.Shiftling()

    def create_evolved(self) -> creature.Morphagon:
        return creature.Morphagon()
