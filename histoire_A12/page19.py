def page19(gameState: dict) -> int:
    res: int = -2

    print("Après avoir examiné la plante sous toutes ses coutures, tu dois prendre ta décision.")
    print("1 - Manger la plante")
    print("2 - Ne pas la manger et continuer ton chemin")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        res = 20
    elif choix == "2":
        print("Tu laisses la plante derrière toi et avances prudemment.")
        gameState["faim"] -= 10
        res = 21

    return res