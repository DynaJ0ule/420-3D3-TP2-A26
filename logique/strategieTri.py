from abc import ABC, abstractmethod

class StrategieTri(ABC):
    @abstractmethod
    def trier(self, liste: list) -> list:
        pass