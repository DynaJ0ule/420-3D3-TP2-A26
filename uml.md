```mermaid
classDiagram
    class _Composant_ {
        + id: int
        + nom: str
        + description: str
        + prix: float
        + nb_ventes: int
        + image_url: str
        + prix_total()* -> float
        + nb_items()* -> int
        + est_bundle()* -> bool
    }
    class _Feuille_ {}
    class Composite {
        - _enfants: list[Composant]
        + ajouter()
        + retirer()
    }

    class ProduitNumerique{
        + prix_total() -> float
        + nb_items() -> int
        + est_bundle() -> bool
    }

    class  Bundle {
        + rabais: float
    }

    class _StrategieTri_ {
        + trier(liste: list)* -> list
    }

    class TriPrix {}
    class TriNom {}
    class TriPopularite {}

    class _StrategieAffichage_ {
        + afficher(produit)* -> dict
    }

    class AffichageCompact {}
    class AffichageDetaille {}

    class Catalogue {
        - _strategieTri
        - _strategieAffichage
    }

    Feuille --|> _Composant_
    Composite --|> _Composant_
    ProduitNumerique --|> Feuille

    Bundle --|> Composite
    Bundle o-- ProduitNumerique

    Catalogue o-- _StrategieTri_
    Catalogue o-- _StrategieAffichage_
    Catalogue o-- _Composant_

    _StrategieTri_ <|-- TriPrix
    _StrategieTri_ <|-- TriNom
    _StrategieTri_ <|-- TriPopularite
    _StrategieAffichage_ <|-- AffichageCompact
    _StrategieAffichage_ <|-- AffichageDetaille
```
