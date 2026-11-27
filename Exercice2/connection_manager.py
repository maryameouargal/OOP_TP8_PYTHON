from datetime import datetime


class ConnectionManager:
    """Gestionnaire de contexte qui simule une connexion à un service.
    Il journalise la connexion et la déconnexion, et signale les erreurs."""

    def __init__(self, service_name, fichier_log=None):
        self.service_name = service_name
        self.fichier_log = fichier_log
        self.connecte = False

    def _log(self, message):
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ligne = f"[{instant}] {message}"
        print(ligne)
        # Si un fichier de log est fourni, on y écrit aussi
        if self.fichier_log:
            with open(self.fichier_log, "a", encoding="utf-8") as f:
                f.write(ligne + "\n")

    def __enter__(self):
        self.connecte = True
        self._log(f"Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connecte = False
        self._log(f"Déconnexion de {self.service_name}.")
        if exc_type is not None:
            self._log(f"Erreur détectée : {exc_type.__name__} — {exc_value}")
        # On retourne False pour laisser l'exception se propager
        return False

    def executer(self, action):
        """Simule une action sur le service connecté."""
        if not self.connecte:
            raise RuntimeError("Impossible d'exécuter : non connecté.")
        self._log(f"Action exécutée sur {self.service_name} : {action}")
        return f"{action} terminée"