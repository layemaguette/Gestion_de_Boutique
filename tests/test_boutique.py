import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from boutique import (ErreurMetier, authentifier, ajouter_produit, entree_stock,
                      total_vente, enregistrer_vente, produits_stock_bas)


class TestBoutique(unittest.TestCase):
    def setUp(self):
        self.stock = {}
        ajouter_produit(self.stock, "P1", "Riz 5kg", 3500, quantite=20, seuil=5)
        ajouter_produit(self.stock, "P2", "Huile 1L", 1200, quantite=6, seuil=5)

    def test_ct1_connexion_valide(self):                  # US1
        self.assertTrue(authentifier({"gerant": "abc123"}, "gerant", "abc123"))

    def test_ct2_mauvais_mot_de_passe(self):              # US1
        self.assertFalse(authentifier({"gerant": "abc123"}, "gerant", "faux"))

    def test_ct3_ajout_produit_valide(self):              # US2
        self.assertEqual(self.stock["P1"]["prix"], 3500)

    def test_ct4_prix_negatif_refuse(self):               # US2
        with self.assertRaises(ErreurMetier):
            ajouter_produit(self.stock, "P3", "Sucre", -100)

    def test_ct5_entree_stock_valide(self):               # US3
        self.assertEqual(entree_stock(self.stock, "P1", 10), 30)

    def test_ct6_entree_quantite_invalide(self):          # US3
        with self.assertRaises(ErreurMetier):
            entree_stock(self.stock, "P1", 0)
        self.assertEqual(self.stock["P1"]["quantite"], 20)

    def test_ct7_total_vente(self):                       # US4
        self.assertEqual(total_vente(self.stock, [("P1", 2), ("P2", 3)]), 10600)

    def test_ct7b_vente_decremente_stock(self):           # US4
        self.assertEqual(enregistrer_vente(self.stock, [("P1", 2)]), 7000)
        self.assertEqual(self.stock["P1"]["quantite"], 18)

    def test_ct8_stock_insuffisant(self):                 # US4
        with self.assertRaises(ErreurMetier):
            enregistrer_vente(self.stock, [("P1", 21)])
        self.assertEqual(self.stock["P1"]["quantite"], 20)

    def test_ct9_alerte_stock_bas(self):                  # US5
        enregistrer_vente(self.stock, [("P2", 2)])
        self.assertEqual(produits_stock_bas(self.stock), ["P2"])


if __name__ == "__main__":
    unittest.main()
