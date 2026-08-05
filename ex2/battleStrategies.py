from abc import ABC, abstractmethod
import ex1.creature
import ex0.creature


class BattleStrategy(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def act(self, persona: ex0.creature.Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, persona: ex0.creature.Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, persona: ex0.creature.Creature) -> bool:
        return True

    def act(self, persona: ex0.creature.Creature) -> None:
        print(persona.attack())


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, persona: ex0.creature.Creature) -> bool:
        if isinstance(persona, ex1.creature.TransformCapability):
            return True
        else:
            return False

    def act(self, persona: ex0.creature.Creature) -> None:
        if isinstance(persona, ex1.creature.TransformCapability):
            print(persona.transform())
            print(persona.attack())
            print(persona.revert())
        else:
            raise Exception(
                            f"Invalid Creature '{persona.name}'"
                            "for this aggressive strategy"
                            )


class DefensiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, persona: ex0.creature.Creature) -> bool:
        if isinstance(persona, ex1.creature.HealCapability):
            return True
        else:
            return False

    def act(self, persona: ex0.creature.Creature) -> None:
        if isinstance(persona, ex1.creature.HealCapability):
            print(persona.attack())
            print(persona.heal())
        else:
            raise Exception(
                            f"Invalid Creature '{persona.name}'"
                            "for this defensive strategy"
                           )
