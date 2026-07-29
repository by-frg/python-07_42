from abc import ABC, abstractmethod
import ex1


class BattleStrategy(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def act(self) -> None:
        pass

    #@abstractmethod
    def is_valid(self) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self):
        super().__init__()

    def act(self, Creature) -> None:
        return Creature.attack()
# FIQUEI AQUI - esta syntax esta a funcionar.
# CONTINUAR: criar todas as estrategias restantes   
# Voltar a definir o isvalid como abstract method
