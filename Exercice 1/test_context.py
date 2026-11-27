from pathlib import Path

from temp_file_writer import TempFileWriter
from temp_file_context import temp_file
from multi_ressources import ecrire_dans_plusieurs_fichiers

print("Partie 1 : classe manuelle ")
with TempFileWriter("temp1.txt") as f:
    f.write("Contenu temporaire\n")
print("temp1.txt existe après le with ?", Path("temp1.txt").exists())

print()

print(" Partie 2 : contextmanager ")
with temp_file("temp2.txt") as f:
    f.write("Autre test\n")
print("temp2.txt existe après le with ?", Path("temp2.txt").exists())

print()

print(" Partie 3 : ExitStack ")
noms = ["a.txt", "b.txt", "c.txt"]
ecrire_dans_plusieurs_fichiers(noms, "test\n")
for nom in noms:
    print(f"{nom} existe ?", Path(nom).exists())

print()

print("Test : exception dans le bloc with ")
try:
    with TempFileWriter("temp3.txt") as f:
        f.write("Avant erreur\n")
        raise RuntimeError("Oups, erreur volontaire")
except RuntimeError as e:
    print("Erreur attrapée :", e)
print("temp3.txt existe après l'exception ?", Path("temp3.txt").exists())