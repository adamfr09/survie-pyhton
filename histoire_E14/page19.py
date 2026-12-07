from mort import mort

def page19(gameState: dict) -> int:
    res: int = -2

    print("Après avoir examiné la plante sous toutes ses coutures, tu dois prendre ta décision.")
    print("1 - Manger la plante")
    print("2 - Ne pas la manger et continuer ton chemin")

    choix = input("> ")
    if choix == "1":
        res = 20
    elif choix == "2":
        print("Tu laisses la plante derrière toi et avances prudemment.")
        gameState["faim"] -= 10
        res = 21
    else:
        print("choix invalide.")
        res = 19

    mort(gameState)
    return res
