from abc import ABC
from composant import Composant

class Feuille(Composant, ABC):
    """Feuille — ne délègue pas."""
    pass