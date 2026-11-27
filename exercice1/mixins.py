import json
from abc import ABC, abstractmethod
from copy import deepcopy
from datetime import datetime


class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")


# ---------------- Extensions ----------------
class Serializable:
    """Sérialise les attributs publics (ceux ne commençant pas par '_')."""
    def to_json(self):
        publics = {k: v for k, v in vars(self).items() if not k.startswith("_")}
        return json.dumps(publics, ensure_ascii=False)


class Historisable:
    """Conserve un historique des actions (texte horodaté)."""
    @property
    def actions(self):
        if not hasattr(self, "_actions"):
            self._actions = []
        return self._actions

    def noter_action(self, action):
        self.actions.append((datetime.now(), action))


class ValidableABC(ABC):
    """Version abstraite : la classe cliente doit dire QUELS champs sont requis."""
    @abstractmethod
    def champs_requis(self):
        ...

    def valider(self):
        for champ in self.champs_requis():
            if not getattr(self, champ, None):
                raise ValueError(f"Champ manquant : {champ}")
        print("Validation OK")
