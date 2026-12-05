def page18(gameState: dict) -> int:
    res: int = -2
    print("En montant sur les hauteurs de l'île, tu repères un ancien poste d'observation en bois.")
    print("L'accès est en partie bloqué par d'épaisses lianes.")
    print("1 - Couper les lianes pour fouiller le poste  2 - Observer les environs")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        if "couteau" in gameState["inventaire"]:
            print("Avec ton couteau, tu dégages l'entrée et récupères des cordes solides.")
            if "cordes_solides" not in gameState["inventaire"]:
                gameState["inventaire"].append("cordes_solides")
            res = 22
        else:
            print("Sans outil pour couper les lianes, tu ne peux pas entrer. Tu rebrousses chemin.")
            gameState["energie"] -= 10
            res = 21
    else:
        print("Depuis le poste, tu observes les courants et les reliefs. Tu notes quelques repères utiles.")
        if "indice_relief" not in gameState["inventaire"]:
            gameState["inventaire"].append("indice_relief")
        res = 22

    return res
