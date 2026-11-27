import io
import json
import unittest
from contextlib import redirect_stdout
from document import Document, DocumentComplet
from mixins import ValidableABC


def capter(f):
    buf = io.StringIO()
    with redirect_stdout(buf):
        f()
    return buf.getvalue()


class TestDocument(unittest.TestCase):
    def test_sauvegarde(self):
        sortie = capter(Document("Rapport", "x").sauvegarder)
        self.assertIn("[LOG] Action à", sortie)
        self.assertIn("Validation OK", sortie)
        self.assertIn("Document 'Rapport' sauvegardé.", sortie)

    def test_titre_manquant(self):
        for t in ("", None):
            with self.assertRaises(ValueError):
                capter(Document(t, "x").sauvegarder)

    def test_mro(self):
        noms = [c.__name__ for c in Document.__mro__]
        self.assertEqual(noms[:3], ["Document", "Horodatable", "Validable"])


class TestExtensions(unittest.TestCase):
    def test_to_json_sans_attributs_prives(self):
        d = DocumentComplet("T", "C")
        capter(d.sauvegarder)
        self.assertEqual(json.loads(d.to_json()), {"titre": "T", "contenu": "C"})

    def test_historique(self):
        d = DocumentComplet("T", "C")
        capter(d.sauvegarder)
        capter(d.sauvegarder)
        self.assertEqual([a for _, a in d.actions], ["sauvegarde", "sauvegarde"])

    def test_abc_non_instanciable_sans_champs_requis(self):
        with self.assertRaises(TypeError):
            ValidableABC()

    def test_validation_abc(self):
        with self.assertRaises(ValueError):
            capter(DocumentComplet("T", "").sauvegarder)


if __name__ == "__main__":
    unittest.main()
