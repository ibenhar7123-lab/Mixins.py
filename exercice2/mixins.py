import json
from copy import deepcopy
from datetime import datetime


def _champs_publics(obj):
    """Attributs métier : ceux qui ne commencent pas par '_'."""
    return {k: v for k, v in vars(obj).items() if not k.startswith("_")}


class Serializable:
    def to_json(self):
        return json.dumps(_champs_publics(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Historisable:
    """L'historique est stocké dans _historique (privé => exclu du JSON)."""
    @property
    def historique(self):
        if not hasattr(self, "_historique"):
            self._historique = []
        return self._historique

    def enregistrer_etat(self):
        self.historique.append((datetime.now(), deepcopy(_champs_publics(self))))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Horodatable:
    """Extension : date de dernière opération."""
    def toucher(self):
        self._derniere_operation = datetime.now()

    @property
    def derniere_operation(self):
        return getattr(self, "_derniere_operation", None)


class ExportCsv:
    """Extension : export CSV (en-têtes + une ligne) des champs publics."""
    def to_csv(self, sep=";"):
        champs = _champs_publics(self)
        return sep.join(champs) + "\n" + sep.join(str(v) for v in champs.values())
