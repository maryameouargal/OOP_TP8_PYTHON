from pathlib import Path

from taches import tache_normale, tache_avec_erreur

fichier_log = "journal.txt"

# On repart d'un fichier vide pour un test propre
Path(fichier_log).write_text("", encoding="utf-8")

print(" Partie 2 : composition avec ExitStack ")
tache_normale(fichier_log)

print()
print(" Le Contenu du journal ")
print(Path(fichier_log).read_text(encoding="utf-8"))

print()
print("Partie 3 : simulation d'erreur ")
try:
    tache_avec_erreur(fichier_log)
except RuntimeError as e:
    print(f"Exception attrapée dans le test : {e}")

print()
print(" Contenu final du journal ")
print(Path(fichier_log).read_text(encoding="utf-8"))