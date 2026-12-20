def entree_stock(stock, quantite):
    if quantite <= 0:
        raise ValueError("Quantité invalide")
    return stock + quantite

