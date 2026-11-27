from document import Document, DocumentComplet

doc = Document("Rapport", "Contenu important")
doc.sauvegarder()

print("--- extensions ---")
dc = DocumentComplet("Rapport", "Contenu important")
dc.sauvegarder()
print(dc.to_json())
print(len(dc.actions), "action(s) historisée(s)")

try:
    Document("", "x").sauvegarder()
except ValueError as e:
    print("Erreur:", e)
