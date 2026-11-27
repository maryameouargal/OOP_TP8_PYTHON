import csv
from datetime import datetime


class BatchProcessor:
    """Gestionnaire de contexte qui traite un CSV ligne par ligne
    et journalise chaque étape dans un fichier de log.

    Utilisation :
        with BatchProcessor("operations.csv", "journal.log") as bp:
            bp.executer_tout()
    """

    def __init__(self, chemin_csv, chemin_log="journal.log"):
        self.chemin_csv = chemin_csv
        self.chemin_log = chemin_log
        self.fichier_csv = None
        self.fichier_log = None
        self.resultat = 0
        self.nb_lignes = 0
        self.nb_erreurs = 0

    def _log(self, message):
        """Écrit une ligne horodatée dans le journal (et sur la console)."""
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ligne = f"[{instant}] {message}"
        print(ligne)
        if self.fichier_log is not None:
            self.fichier_log.write(ligne + "\n")
            self.fichier_log.flush()  # on force l'écriture tout de suite

    def __enter__(self):
        # Ouverture des deux ressources avec gestion explicite des erreurs
        try:
            self.fichier_csv = open(self.chemin_csv, "r", encoding="utf-8", newline="")
        except OSError as e:
            raise RuntimeError(
                f"Impossible d'ouvrir le CSV '{self.chemin_csv}' : {e}"
            ) from e

        try:
            self.fichier_log = open(self.chemin_log, "a", encoding="utf-8")
        except OSError as e:
            # Si le log ne s'ouvre pas, on ferme le CSV déjà ouvert
            self.fichier_csv.close()
            self.fichier_csv = None
            raise RuntimeError(
                f"Impossible d'ouvrir le journal '{self.chemin_log}' : {e}"
            ) from e

        self._log(f"Ouverture du lot '{self.chemin_csv}'")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # On ferme TOUJOURS les deux fichiers, même en cas d'erreur
        if exc_type is not None:
            self._log(f"Erreur pendant le traitement : {exc_type.__name__} — {exc_value}")
        else:
            self._log(
                f"Fin du lot '{self.chemin_csv}' — "
                f"{self.nb_lignes} ligne(s), {self.nb_erreurs} erreur(s)"
            )

        # Fermeture dans l'ordre inverse de l'ouverture (log puis csv)
        if self.fichier_log is not None:
            try:
                self.fichier_log.close()
            except OSError:
                pass
            self.fichier_log = None
        if self.fichier_csv is not None:
            try:
                self.fichier_csv.close()
            except OSError:
                pass
            self.fichier_csv = None

        # On laisse l'exception se propager
        return False

    def _traiter_ligne(self, action, valeur):
        """Simule le traitement d'une ligne. Lève ValueError si invalide."""
        if action == "ajouter":
            self.resultat += valeur
        elif action == "soustraire":
            self.resultat -= valeur
        elif action == "multiplier":
            self.resultat *= valeur
        elif action == "diviser":
            if valeur == 0:
                raise ValueError("Division par zéro impossible.")
            self.resultat /= valeur
        else:
            raise ValueError(f"Action inconnue : '{action}'")

    def executer_tout(self):
        """Lit le CSV et traite chaque ligne, en continuant après une erreur
        de ligne. Les erreurs graves (ex. CSV illisible) remontent."""
        lecteur = csv.DictReader(self.fichier_csv)
        for numero, ligne in enumerate(lecteur, start=1):
            self.nb_lignes += 1
            action = (ligne.get("action") or "").strip()
            valeur_brute = (ligne.get("valeur") or "").strip()

            try:
                valeur = float(valeur_brute) if valeur_brute else 0
                self._traiter_ligne(action, valeur)
                self._log(
                    f"Ligne {numero} OK : {action} {valeur} "
                    f"(résultat = {self.resultat})"
                )
            except ValueError as e:
                self.nb_erreurs += 1
                self._log(f"Ligne {numero} ignorée : {e}")

        return self.resultat