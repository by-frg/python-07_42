from . import creature
from ex0 import CreatureFactory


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
