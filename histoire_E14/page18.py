from mort import mort

def page18(gameState: dict) -> int:
    res: int = -2

    print("En montant sur les hauteurs de l'île, tu repères un vieux poste d'observation en bois.")
    print("L'accès est partiellement bloqué par des lianes épaisses.")
    print("1 - Couper les lianes pour fouiller l'abri")
    print("2 - Observer les environs depuis le bord et noter les repères")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        if "couteau" in gameState["inventaire"]:
            print("Avec ton couteau, tu tranches les lianes et récupères des cordes solides.")
            if "cordes_solides" not in gameState["inventaire"]:
                gameState["inventaire"].append("cordes_solides")
            res = 22
        else:
            print("Dommage, tu n'as pas de couteau pour couper ces lianes épaisses ; tu rebrousses chemin.")
            gameState["faim"] -= 10
            res = 21
    elif choix == "2":
        print("Tu notes la direction des courants et des reliefs de l'île.")
        if "indice_relief" not in gameState["inventaire"]:
            gameState["inventaire"].append("indice_relief")
        res = 22

    mort(gameState)
    return res
