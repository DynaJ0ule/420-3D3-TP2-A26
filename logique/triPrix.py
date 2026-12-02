from logique.strategieTri import StrategieTri
from models.produitNumerique import ProduitNumerique

class TriPrix(StrategieTri):
    def trier(self, liste: list[ProduitNumerique]) -> list:
        return sorted(liste, key=lambda p: p.prix_total())