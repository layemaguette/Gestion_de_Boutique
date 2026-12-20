"""Règles métier de BoutiqueGest (US1 à US5)."""


class ErreurMetier(ValueError):
    """Erreur levée lorsqu'une règle métier est violée."""


def authentifier(utilisateurs, login, mot_de_passe):
    """US1 : renvoie True si le couple login / mot de passe est valide."""
    return utilisateurs.get(login) == mot_de_passe and mot_de_passe != ""


def ajouter_produit(stock, code, nom, prix, quantite=0, seuil=5):
    """US2 : ajoute un produit ; refuse prix <= 0, quantité < 0, code en double."""
    if code in stock:
        raise ErreurMetier("Code produit déjà existant")
    if prix <= 0:
        raise ErreurMetier("Le prix doit être strictement positif")
    if quantite < 0:
        raise ErreurMetier("La quantité initiale ne peut pas être négative")
    stock[code] = {"nom": nom, "prix": prix, "quantite": quantite, "seuil": seuil}


def entree_stock(stock, code, quantite):
    """US3 : ajoute une quantité > 0 au stock d'un produit existant."""
    if code not in stock:
        raise ErreurMetier("Produit inconnu")
    if quantite <= 0:
        raise ErreurMetier("Quantité d'entrée invalide")
    stock[code]["quantite"] += quantite
    return stock[code]["quantite"]


def total_vente(stock, lignes):
    """US4 : total d'une vente = somme prix x quantité. lignes = [(code, qte)]."""
    total = 0
    for code, qte in lignes:
        if code not in stock:
            raise ErreurMetier("Produit inconnu")
        total += stock[code]["prix"] * qte
    return total


def enregistrer_vente(stock, lignes):
    """US4 : enregistre la vente, décrémente le stock, renvoie le total.
    Refuse toute quantité <= 0 ou supérieure au stock (aucune modification partielle)."""
    if not lignes:
        raise ErreurMetier("Vente vide")
    for code, qte in lignes:
        if code not in stock:
            raise ErreurMetier("Produit inconnu")
        if qte <= 0:
            raise ErreurMetier("Quantité vendue invalide")
        if qte > stock[code]["quantite"]:
            raise ErreurMetier("Stock insuffisant")
    total = total_vente(stock, lignes)
    for code, qte in lignes:
        stock[code]["quantite"] -= qte
    return total


def produits_stock_bas(stock):
    """US5 : codes des produits dont la quantité est <= au seuil d'alerte."""
    return sorted(c for c, p in stock.items() if p["quantite"] <= p["seuil"])
