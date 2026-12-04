from logique.strategieAffichage import StrategieAffichage

class AffichageCompact(StrategieAffichage):

    def afficher(self, produit) -> dict:
        return {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "est_bundle": produit.est_bundle(),
        }