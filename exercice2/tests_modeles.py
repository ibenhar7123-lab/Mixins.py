import io
import json
import unittest
from contextlib import redirect_stdout
from modeles import Contrat, Commande


def capter(f, *a):
    buf = io.StringIO()
    with redirect_stdout(buf):
        f(*a)
    return buf.getvalue()


class TestContrat(unittest.TestCase):
    def test_json_sans_historique(self):
        c = Contrat(1, "Initial")
        capter(c.modifier, "Révisé")
        self.assertEqual(json.loads(c.to_json()), {"id": 1, "description": "Révisé"})

    def test_journal(self):
        c = Contrat(1, "Initial")
        self.assertIn("Modification du contrat 1", capter(c.modifier, "X"))

    def test_historique_conserve_ancien_etat(self):
        c = Contrat(1, "Initial")
        capter(c.modifier, "V2")
        capter(c.modifier, "V3")
        etats = [e for _, e in c.historique]
        self.assertEqual([e["description"] for e in etats], ["Initial", "V2"])
        self.assertNotIn("historique", etats[0])

    def test_historiques_independants(self):
        a, b = Contrat(1, "a"), Contrat(2, "b")
        capter(a.modifier, "a2")
        self.assertEqual(len(b.historique), 0)

    def test_aller_retour_json(self):
        c = Contrat.from_json('{"id": 5, "description": "D"}')
        self.assertEqual((c.id, c.description), (5, "D"))

    def test_from_json_invalide(self):
        with self.assertRaises(TypeError):
            Contrat.from_json('{"id": 5}')
        with self.assertRaises(json.JSONDecodeError):
            Contrat.from_json("nope")

    def test_horodatage_et_csv(self):
        c = Contrat(1, "A")
        self.assertIsNone(c.derniere_operation)
        capter(c.modifier, "B")
        self.assertIsNotNone(c.derniere_operation)
        self.assertEqual(c.to_csv(), "id;description\n1;B")


class TestCommande(unittest.TestCase):
    def test_composition_sans_historique(self):
        cmd = Commande(1, "Acme", 10)
        self.assertFalse(hasattr(cmd, "historique"))
        capter(cmd.changer_montant, 20)
        self.assertEqual(json.loads(cmd.to_json())["montant"], 20)


if __name__ == "__main__":
    unittest.main()
