from models.composite import Composite

class Bundle(Composite):
    """Un regroupement de produits numériques ou d'autres bundles."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__(nom)
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url
        self.rabais = rabais
        self.enfants = []

    def prix_total(self) -> float:
        total = sum(enfant.prix_total() for enfant in self._enfants)
        return total * (1 - self.rabais)

    def nb_items(self) -> int:
        return sum(enfant.nb_items() for enfant in self._enfants)

    def est_bundle(self) -> bool:
        return True