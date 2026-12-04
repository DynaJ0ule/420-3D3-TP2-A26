```mermaid
classDiagram
    class Composant {
        + prix_total()* -> float
        + nb_items()* -> int
        + est_bundle()* -> bool
    }
    class Feuille {}
    class Composite {
        - _enfants: list[Composant]
        + ajouter()
        + retirer()
    }

    class ProduitNumerique{
        + id: int
        + nom: str
        + description: str
        + prix: float
        + nb_ventes: int
        + image_url: str
    }

    class  Bundle {
        + id: int
        + nom: str
        + description: str
        + prix: float
        + nb_ventes: int
        + image_url: str
        + rabais: float
    }

    class StrategieTri {
        + trier(liste: list)* -> list
    }

    class TriPrix {}
    class TriNom {}
    class TriPopularite {}

    class StrategieAffichage {
        + afficher(produit)* -> dict
    }

    class AffichageCompact {}
    class AffichageDetaille {}

    class Catalogue {
        - _strategieTri
        - _strategieAffichage
    }

    Feuille --|> Composant
    Composite --|> Composant
    ProduitNumerique --|> Feuille

    Bundle --|> Composite
    Bundle o-- ProduitNumerique

    Catalogue o-- StrategieTri
    Catalogue o-- StrategieAffichage
    Catalogue o-- Composant

    StrategieTri <|-- TriPrix
    StrategieTri <|-- TriNom
    StrategieTri <|-- TriPopularite
    StrategieAffichage <|-- AffichageCompact
    StrategieAffichage <|-- AffichageDetaille
```
