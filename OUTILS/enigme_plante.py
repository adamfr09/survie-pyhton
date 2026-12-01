def enigme_plante(gameState: dict) -> bool:
    """Énigme d'observation botanique sur la plante mystérieuse."""
    res: bool = False
    print("=== ÉNIGME : ANALYSE DE LA PLANTE ===")
    print("Tu observes la plante de près :")
    print("- Ses feuilles sont dentelées et dégagent une odeur de menthe.")
    print("- Sa sève est claire et ne tache pas les doigts.")
    print("- Il y a des insectes dessus.")
    print("D'après ces indices, cette plante est-elle comestible ?")
    print("1 - Oui, c'est une plante médicinale")
    print("2 - Non, elle est sûrement toxique")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")
    if choix == "1":
        res = True
    elif choix == "2":
        res = False

    return res