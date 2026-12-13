from mort import mort

def page25(gameState: dict) -> int:
    res: int = -2

    print("Tu commence à monter la falaise sur un sentier couvert de roches tranchantes.")

    if "chaussures" in gameState["inventaire"]:
        print("Tes chaussures permettent ton avancéeet protègent tes pieds.")
    else:
        print("Dommage, tu n'as pas de chaussures : les pierres coupantes te ralentissent et te blessent.")
        gameState["vie"] -= 15
        print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
        if gameState["vie"] <= 0:
            res = -1

    if res == -2:    #on a rajouté c emorceu apres, pour rajouter un choix. cette ligne continue l'histoire si on est encre en vie.
        print("1 - Poursuivre l'escalade directe vers le point de signalisation")
        print("2 - Emprunter le passage latéral près de la paroi")

        choix: str = ""
        while choix not in ("1", "2"):
            choix = input("> ")
            if choix not in ("1", "2"):
                print("Choix invalide. Tape 1 ou 2.")

        if choix == "1":
            res = 27
        elif choix == "2":
            res = 28

    if mort(gameState) == -1:
        res = -1
    return res
