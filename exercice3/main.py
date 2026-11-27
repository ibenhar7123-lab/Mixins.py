from tache import Tâche

t = Tâche("Préparer la réunion", "Version 1")
t.mettre_a_jour("Version 2")
t.mettre_a_jour("Version 3")
t.afficher_historique()

try:
    t.titre = "   "
except ValueError as e:
    print("Erreur:", e)
try:
    Tâche("")
except ValueError as e:
    print("Erreur:", e)
