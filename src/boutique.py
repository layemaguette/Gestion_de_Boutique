def valider_produit(nom, prix, stock=0):
    if not nom or not nom.strip():
        raise ValueError("Nom obligatoire")
    if prix < 0:
        raise ValueError("Prix invalide")
    if stock < 0:
        raise ValueError("Stock invalide")
    return {"nom": nom.strip(), "prix": prix, "stock": stock}

def entree_stock(stock, quantite):
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    return stock + quantite