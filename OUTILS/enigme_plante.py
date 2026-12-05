def enigme_plante(gameState: dict) -> bool:
    """Énigme fictive d'observation botanique, sans valeur d'identification réelle."""
    res: bool = False
    print("=== ÉNIGME : LA PLANTE AUX FLEURS VIOLETTES ===")
    print("Dans cette énigme fictive, tu observes trois indices :")
    print("- Les feuilles sont dentelées et dégagent une odeur mentholée.")
    print("- La sève est claire.")
    print("- Des insectes se posent sur les feuilles.")
    print("Attention : dans la réalité, ces indices ne permettent pas de savoir si une plante est comestible ou médicinale. Ici, ils servent uniquement à résoudre l'énigme du jeu.")
    print("1 - La plante est présentée comme médicinale dans cette énigme")
    print("2 - Je préfère ne pas tirer de conclusion")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        res = True
    return res
