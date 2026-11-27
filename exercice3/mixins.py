from copy import deepcopy
from datetime import datetime


class ValidationMixin:
    """Le titre doit TOUJOURS être renseigné (à la création comme à chaque affectation)."""
    def __setattr__(self, nom, valeur):
        if nom == "titre":
            if not isinstance(valeur, str) or not valeur.strip():
                raise ValueError("Le titre est obligatoire et ne peut pas être vide.")
        super().__setattr__(nom, valeur)


class HistoriqueMixin:
    """Conserve chaque version antérieure de la description."""
    def _versions(self):
        if "_versions_anterieures" not in self.__dict__:
            self._versions_anterieures = []
        return self._versions_anterieures

    def archiver_version(self, description):
        self._versions().append((datetime.now(), deepcopy(description)))

    @property
    def versions(self):
        return list(self._versions())  # copie : l'historique reste protégé


class JournalisationMixin:
    def journaliser(self, action):
        print(f"[{datetime.now()}] {action}")
