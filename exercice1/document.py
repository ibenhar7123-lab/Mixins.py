from mixins import (Horodatable, Validable, Serializable, Historisable, ValidableABC)


class Document(Horodatable, Validable):
    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        print(f"Document '{self.titre}' sauvegardé.")


class DocumentComplet(Horodatable, Serializable, Historisable, ValidableABC):
    """Compose les extensions : sérialisation, historique, validation abstraite."""
    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def champs_requis(self):
        return ["titre", "contenu"]

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.noter_action("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")
