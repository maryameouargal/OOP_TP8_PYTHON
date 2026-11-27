from pathlib import Path

from batch_processor import BatchProcessor

# On repart d'un journal vide pour un test reproductible
Path("journal.log").write_text("", encoding="utf-8")

print("Traitement normal ")
with BatchProcessor("operations.csv", "journal.log") as bp:
    resultat = bp.executer_tout()
    print(f"Résultat final : {resultat}")

print()
print(" Contenu du journal après le traitement normal")
print(Path("journal.log").read_text(encoding="utf-8"))

print()
print("Test : CSV inexistant ")
try:
    with BatchProcessor("fichier_absent.csv", "journal.log") as bp:
        bp.executer_tout()
except RuntimeError as e:
    print(f"Erreur attrapée : {e}")

print()
print("Test : exception volontaire pendant le traitement")
try:
    with BatchProcessor("operations.csv", "journal.log") as bp:
        bp.executer_tout()
        raise RuntimeError("Crash volontaire après le lot")
except RuntimeError as e:
    print(f"Erreur attrapée : {e}")

print()
print("Vérification : les fichiers sont bien fermés ")
print("bp.fichier_csv est None ?", bp.fichier_csv is None)
print("bp.fichier_log est None ?", bp.fichier_log is None)