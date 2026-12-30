# Fiches d'anomalies

## AN-01 : test du stock impossible à exécuter
- Date : 30/12/2026
- Gravité : bloquante
- Constat : ImportError sur `tests/test_stock.py`.
- Cause : la fonction `entree_stock` était absente du code.
- Correction : ajout dans `src/boutique.py` (commit 18f9857).
- Statut : **fermée** (CT05 et CT06 passent)

## AN-02 : dossier docs supprimé
- Date : 29/12/2026
- Gravité : majeure
- Constat : les documents du dossier `docs/` ont disparu après une fusion.
- Cause : commit 005fbce « Suppression du dossier docs ».
- Correction : restauration (commit 8577a29).
- Statut : **fermée**

## AN-03 : sortie de stock à la vente non gérée
- Date : 30/12/2026
- Gravité : majeure (à confirmer selon le sujet)
- Constat : aucune fonction ne diminue le stock après une vente ni ne refuse un stock insuffisant.
- Correction proposée : ajouter la fonction et ses tests.
- Statut : **ouverte**
