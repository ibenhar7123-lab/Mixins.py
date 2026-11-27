from modeles import Contrat, Commande

c = Contrat(1, "Initial")
c.modifier("Révisé")
print(c.to_json())
print("Historique :", c.historique[0][1])
print(c.to_csv())

cmd = Commande(7, "Acme", 120.0)
cmd.changer_montant(150.0)
print(cmd.to_json())
print(Contrat.from_json('{"id": 2, "description": "Chargé"}').description)
