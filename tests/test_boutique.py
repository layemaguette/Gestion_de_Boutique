import pytest
from src.produit import valider_produit

def test_produit_valide():
    assert valider_produit("Riz", 500, 10)["nom"] == "Riz"

def test_produit_prix_negatif():
    with pytest.raises(ValueError):
        valider_produit("Riz", -5)