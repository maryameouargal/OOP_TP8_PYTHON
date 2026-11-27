from contextlib import contextmanager
from pathlib import Path


@contextmanager
def temp_file(nom_fichier="temp2.txt"):
    """Version générateur du gestionnaire : plus courte, même comportement."""
    path = Path(nom_fichier)
    f = path.open("w", encoding="utf-8")
    try:
        yield f
    finally:
        # finally garantit le nettoyage même si une exception survient
        f.close()
        if path.exists():
            path.unlink()