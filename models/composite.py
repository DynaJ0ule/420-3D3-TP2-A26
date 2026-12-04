from models.composant import Composant
from abc import ABC

class Composite(Composant, ABC):
    """Nœud intermédiaire — délègue à ses enfants."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self._enfants: list[Composant] = []

    def ajouter(self, enfant: Composant) -> None:
        self._enfants.append(enfant)

    def retirer(self, enfant: Composant) -> None:
        self._enfants.remove(enfant)