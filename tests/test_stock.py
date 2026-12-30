import pytest
from src.boutique import entree_stock

def test_entree_valide():
    assert entree_stock(10, 5) == 15

def test_entree_quantite_nulle():
    with pytest.raises(ValueError):
        entree_stock(10, 0)