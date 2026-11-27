import io
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from tache import Tâche
from mixins import ValidationMixin, HistoriqueMixin, JournalisationMixin


def capter(f, *a):
    buf = io.StringIO()
    with redirect_stdout(buf):
        f(*a)
    return buf.getvalue()


def creer(*a):
    buf = io.StringIO()
    with redirect_stdout(buf):
        t = Tâche(*a)
    return t, buf.getvalue()


class TestTache(unittest.TestCase):
    def test_creation_journalisee(self):
        t, sortie = creer("A", "d")
        self.assertIn("Création de la tâche 'A'", sortie)
        self.assertIsInstance(t.date_creation, datetime)

    def test_titre_invalide(self):
        for titre in ("", "   ", None, 42):
            with self.assertRaises(ValueError):
                Tâche(titre)

    def test_titre_invalide_apres_creation(self):
        t, _ = creer("A")
        with self.assertRaises(ValueError):
            t.titre = ""
        self.assertEqual(t.titre, "A")

    def test_titre_valide_modifiable(self):
        t, _ = creer("A")
        t.titre = "B"
        self.assertEqual(t.titre, "B")

    def test_mise_a_jour_historise(self):
        t, _ = creer("A", "v1")
        sortie = capter(t.mettre_a_jour, "v2")
        capter(t.mettre_a_jour, "v3")
        self.assertEqual(t.description, "v3")
        self.assertEqual([v for _, v in t.versions], ["v1", "v2"])
        self.assertIn("Mise à jour", sortie)

    def test_historique_protege(self):
        t, _ = creer("A", "v1")
        capter(t.mettre_a_jour, "v2")
        t.versions.clear()
        self.assertEqual(len(t.versions), 1)

    def test_historiques_independants(self):
        a, _ = creer("A", "x")
        b, _ = creer("B", "y")
        capter(a.mettre_a_jour, "x2")
        self.assertEqual(len(b.versions), 0)

    def test_afficher_historique(self):
        t, _ = creer("A", "v1")
        self.assertIn("Aucune version", capter(t.afficher_historique))
        capter(t.mettre_a_jour, "v2")
        self.assertIn("v1 (", capter(t.afficher_historique))

    def test_composition_sans_hierarchie(self):
        bases = Tâche.__bases__
        self.assertEqual(bases, (ValidationMixin, HistoriqueMixin, JournalisationMixin))
        for m in bases:
            self.assertEqual(m.__bases__, (object,))


if __name__ == "__main__":
    unittest.main()
