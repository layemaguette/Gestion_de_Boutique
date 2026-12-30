# Plan de tests – Gestion_de_Boutique

## Objectif et périmètre
Vérifier les règles métier du dossier `src/` : connexion, produit, stock, vente et alerte.

## Environnement
Python 3.13, pytest. Commande : `python -m pytest -v`

## Critère d'acceptation
Tous les tests passent et aucune anomalie bloquante n'est ouverte.

## Cas de test
| ID | Fonction | Données | Résultat attendu | Test |
|---|---|---|---|---|
| CT01 | verifier_connexion | admin / 1234 | True | test_connexion_valide |
| CT02 | verifier_connexion | admin / 0000 | False | test_connexion_mauvais_mdp |
| CT03 | valider_produit | Riz, 500, 10 | Produit accepté | test_produit_valide |
| CT04 | valider_produit | Riz, -5 | ValueError | test_produit_prix_negatif |
| CT05 | entree_stock | 10 + 5 | 15 | test_entree_valide |
| CT06 | entree_stock | quantité 0 | ValueError | test_entree_quantite_nulle |
| CT07 | total_vente | (500, 2), (1000, 1) | 2000 | test_total_vente |
| CT08 | total_vente | quantité 0 | ValueError | test_total_vente_quantite_invalide |
| CT09 | alerte_stock_bas | stock 4, seuil 5 | True | test_alerte_stock_bas |
| CT10 | alerte_stock_bas | stock 5, seuil 5 (limite) | True | test_alerte_stock_bas |
| CT11 | alerte_stock_bas | stock 6, seuil 5 | False | test_alerte_stock_bas |
