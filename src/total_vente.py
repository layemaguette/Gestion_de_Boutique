def total_vente(lignes):
    """lignes = [(prix_unitaire, quantite), ...]"""
    total = 0
    for prix, qte in lignes:
        if qte <= 0 or prix < 0:
            raise ValueError("Ligne invalide")
        total += prix * qte
    return total