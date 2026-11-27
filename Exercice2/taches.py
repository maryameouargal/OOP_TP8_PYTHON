from contextlib import ExitStack

from connection_manager import ConnectionManager
from logger import Logger


def tache_normale(nom_log="log.txt"):
    """Ouvre un fichier de log et une connexion en même temps,
    puis exécute une action. Tout est fermé proprement en sortie."""
    with ExitStack() as stack:
        log = stack.enter_context(open(nom_log, "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager("Serveur X"))
        resultat = conn.executer("synchronisation des données")
        log.write(f"Résultat : {resultat}\n")
    print("Tâche normale terminée, ressources fermées.")


def tache_avec_erreur(nom_log="log.txt"):
    """Même chose, mais on lève une exception volontaire pour
    vérifier que ExitStack ferme bien les deux ressources."""
    with ExitStack() as stack:
        log = stack.enter_context(open(nom_log, "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager("Base Y"))
        log.write("Début d'une tâche vouée à échouer\n")
        raise RuntimeError("Erreur de traitement volontaire")