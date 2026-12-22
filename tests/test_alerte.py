import pytest
from src.alerte import alerte_stock_bas

@pytest.mark.parametrize("stock, attendu", [(4, True), (5, True), (6, False)])
def test_alerte_stock_bas(stock, attendu):
    assert alerte_stock_bas(stock, 5) is attendu