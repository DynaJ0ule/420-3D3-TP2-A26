from logique.strategieTri import StrategieTri
from models.produitNumerique import ProduitNumerique

class TriPopularite(StrategieTri):
    def trier(self, liste: list[ProduitNumerique]) -> list:
        return sorted(liste, key=lambda p: p.nb_ventes, reverse=True)