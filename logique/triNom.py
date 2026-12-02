from logique.strategieTri import StrategieTri
from models.produitNumerique import ProduitNumerique
from pyuca import Collator

class TriNom(StrategieTri):
    def trier(self, liste: list[ProduitNumerique]) -> list:
        collator = Collator()
        return sorted(
            liste,
            key=lambda produit: collator.sort_key(produit.nom)
        )