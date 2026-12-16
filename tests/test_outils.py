import unittest

from outils import calculer_total_panier, est_disponible, filtrer_produits, valider_email


class TestCatalogue(unittest.TestCase):
    def setUp(self):
        self.produits = [
            {"nom": "Plat en céramique de Nabeul", "categorie": "Poterie", "prix": 45, "stock": 8},
            {"nom": "Tapis berbère de Gafsa", "categorie": "Textile", "prix": 240, "stock": 3},
            {"nom": "Collier en argent", "categorie": "Bijoux", "prix": 120, "stock": 2},
        ]

    def test_filtre_par_categorie(self):
        self.assertEqual(len(filtrer_produits(self.produits, "Poterie")), 1)

    def test_recherche_ignore_accents_et_casse(self):
        resultat = filtrer_produits(self.produits, "toutes", "CERAMIQUE")
        self.assertEqual(resultat[0]["nom"], "Plat en céramique de Nabeul")

    def test_combinaison_categorie_et_recherche(self):
        resultat = filtrer_produits(self.produits, "Textile", "gafsa")
        self.assertEqual(resultat[0]["nom"], "Tapis berbère de Gafsa")


class TestPanier(unittest.TestCase):
    def test_panier_vide(self):
        self.assertEqual(calculer_total_panier([]), 0)

    def test_un_article(self):
        self.assertEqual(calculer_total_panier([{"prix": 45, "quantite": 2}]), 90)

    def test_plusieurs_articles(self):
        lignes = [{"prix": 65, "quantite": 1}, {"prix": 35, "quantite": 3}]
        self.assertEqual(calculer_total_panier(lignes), 170)

    def test_arrondi_aux_centimes(self):
        self.assertEqual(calculer_total_panier([{"prix": 19.99, "quantite": 3}]), 59.97)

    def test_quantite_plafonnee_au_stock(self):
        lignes = [{"prix": 45, "quantite": 20, "stock": 8}]
        self.assertEqual(calculer_total_panier(lignes), 360)


class TestContact(unittest.TestCase):
    def test_email_valide(self):
        self.assertTrue(valider_email("takwa@souk-nour.tn"))

    def test_email_sans_arobase(self):
        self.assertFalse(valider_email("takwa.souk-nour.tn"))


class TestDisponibilite(unittest.TestCase):
    def test_stock_epuise(self):
        self.assertFalse(est_disponible(0))
        self.assertTrue(est_disponible(2))


if __name__ == "__main__":
    unittest.main()
