def passer_ligne() -> None: #on utilise cette fonction pour simuler l'affichage d'un nouveau terminal pour chaque pages, ça permet d'aérere le texte.
    print("\n" *200) #on affiche 200 lignes vides


def passer_suite() -> None: # le joueur appuie sur une touche pour continuer l'histoire, ce qui lui laisse le temps de lire.
    input("(Entrée)")