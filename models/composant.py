from abc import ABC, abstractmethod

class Composant(ABC):

    def __init__(self, id: int):
        self.id = id

    @abstractmethod
    def prix_total(self) -> float:
        pass

    @abstractmethod
    def nb_items(self) -> int:
        pass

    @abstractmethod
    def est_bundle(self) -> bool:
        pass