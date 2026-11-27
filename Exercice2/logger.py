from datetime import datetime


class Logger:
    """Petit journaliseur simple : console + fichier optionnel."""

    def __init__(self, fichier=None):
        self.fichier = fichier

    def ecrire(self, message):
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ligne = f"[{instant}] {message}"
        print(ligne)
        if self.fichier:
            with open(self.fichier, "a", encoding="utf-8") as f:
                f.write(ligne + "\n")