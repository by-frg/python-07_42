from abc import ABC, abstractmethod
import ex1
import ex0


class BattleStrategy(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def act(self, creature: ex0.Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: ex0.Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: ex0.Creature) -> bool:
        return True

    def act(self, creature: ex0.Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: ex0.Creature) -> bool:
        if isinstance(creature, ex1.TransformCapability):
            return True
        else:
            return False

    def act(self, creature: ex0.Creature) -> None:
        if isinstance(creature, ex1.TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
        else:
            raise Exception(
                            f"Invalid Creature '{creature.name}'"
                            "for this aggressive strategy"
                            )


class DefensiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: ex0.Creature) -> bool:
        if isinstance(creature, ex1.HealCapability):
            return True
        else:
            return False

    def act(self, creature: ex0.Creature) -> None:
        if isinstance(creature, ex1.HealCapability):
            print(creature.attack())
            print(creature.heal())
        else:
            raise Exception(
                            f"Invalid Creature '{creature.name}'"
                            "for this defensive strategy"
                           )
