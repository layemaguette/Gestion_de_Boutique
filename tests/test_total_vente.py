import pytest
from src.total_vente import total_vente

def test_total_vente():
    assert total_vente([(500, 2), (1000, 1)]) == 2000

def test_total_vente_quantite_invalide():
    with pytest.raises(ValueError):
        total_vente([(500, 0)])