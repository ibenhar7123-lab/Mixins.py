from datetime import datetime
from mixins import ValidationMixin, HistoriqueMixin, JournalisationMixin


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description=""):
        self.titre = titre                      # validé automatiquement
        self.description = description
        self.date_creation = datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.archiver_version(self.description)
        self.description = description
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")

    def afficher_historique(self):
        if not self.versions:
            print("Aucune version antérieure.")
        for i, (quand, ancienne) in enumerate(self.versions, start=1):
            print(f"v{i} ({quand:%Y-%m-%d %H:%M:%S}) : {ancienne}")


Tache = Tâche  # alias sans accent
