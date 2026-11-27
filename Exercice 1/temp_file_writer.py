from pathlib import Path


class TempFileWriter:
    """Gestionnaire de contexte qui écrit dans un fichier temporaire
    et le supprime automatiquement à la sortie du bloc with."""

    def __init__(self, nom_fichier="temp.txt"):
        self.nom_fichier = nom_fichier

    def __enter__(self):
        # On prépare le chemin et on ouvre le fichier en écriture
        self.filepath = Path(self.nom_fichier)
        self.f = self.filepath.open("w", encoding="utf-8")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        # On ferme toujours le fichier, puis on le supprime
        self.f.close()
        if self.filepath.exists():
            self.filepath.unlink()
        # Retourner False  laisse les exceptions se propager
        return False