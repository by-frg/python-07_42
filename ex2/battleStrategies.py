from abc import ABC, abstractmethod
import ex1


class BattleStrategy(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def act(self) -> None:
        pass

    @abstractmethod
    def is_valid(self) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self):
        super().__init__()

    def is_valid(self, Creature) -> bool:
        return True

    def act(self, Creature) -> None:
        print(Creature.attack())

class AggressiveStrategy(BattleStrategy):
    def __init__(self):
        super().__init__()

    def is_valid(self, Creature) -> bool:
        if isinstance(Creature, ex1.TransformCapability):
            return True
        else:
            return False

    def act(self, Creature) -> None:
        if self.is_valid(Creature):
            print(Creature.transform())
            print(Creature.attack())
            print(Creature.revert())
        else:
            raise Exception(
                f"Invalid Creature '{Creature.name}' for this aggressive strategy")


class DefensiveStrategy(BattleStrategy):
    def __init__(self):
        super().__init__()
    
    def is_valid(self, Creature) -> bool:
        if isinstance(Creature, ex1.HealCapability):
            return True
        else:
            return False

    def act(self, Creature) -> None:
        if self.is_valid(Creature):
            print(Creature.attack())
            print(Creature.heal())
        else:
            raise Exception(
                f"Invalid Creature '{Creature.name}' for this defensive strategy")
