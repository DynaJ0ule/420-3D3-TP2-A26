from abc import ABC
from models.composant import Composant

class Feuille(Composant, ABC):
    """Feuille — ne délègue pas."""
    pass