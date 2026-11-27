from mixins import Serializable, Historisable, Journalisable, Horodatable, ExportCsv


class Contrat(Serializable, Historisable, Journalisable, Horodatable, ExportCsv):
    def __init__(self, id, description):
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.toucher()


class Commande(Serializable, Journalisable, ExportCsv):
    """Autre classe métier : mêmes mixins, composition différente (pas d'historique)."""
    def __init__(self, id, client, montant):
        self.id = id
        self.client = client
        self.montant = montant

    def changer_montant(self, montant):
        self.journaliser(f"Commande {self.id} : {self.montant} -> {montant}")
        self.montant = montant
