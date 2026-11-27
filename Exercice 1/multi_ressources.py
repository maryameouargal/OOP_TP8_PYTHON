from contextlib import ExitStack


def ecrire_dans_plusieurs_fichiers(noms_fichiers, contenu="test\n"):
    """Ouvre plusieurs fichiers en même temps et les ferme tous
    à la sortie du bloc, même en cas d'erreur."""
    with ExitStack() as stack:
        fichiers = [
            stack.enter_context(open(nom, "w", encoding="utf-8"))
            for nom in noms_fichiers
        ]
        for f in fichiers:
            f.write(contenu)
    print(f"{len(noms_fichiers)} fichier(s) écrit(s) et fermé(s).")