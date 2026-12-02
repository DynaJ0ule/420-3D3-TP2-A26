from models.composant import Composant
from abc import ABC

class Composite(Composant, ABC):
    """Nœud intermédiaire — délègue à ses enfants."""

    def __init__(self, id: int):
        super().__init__(id)
        self._enfants: list[Composant] = []

    def ajouter(self, enfant: Composant) -> None:
        self._enfants.append(enfant)

    def retirer(self, enfant: Composant) -> None:
        self._enfants.remove(enfant)