from mort import mort

def page25(gameState: dict) -> int:
    res: int = -2

    print("Tu commences à monter la falaise sur un sentier couvert de roches tranchantes.")

    if "chaussures" in gameState["inventaire"]:
        print("Tes chaussures permettent ton avancée et protègent tes pieds.")
    else:
        print("Dommage, tu n'as pas de chaussures : les pierres coupantes te ralentissent et te blessent.")
        gameState["vie"] -= 15
        print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
        if gameState["vie"] <= 0:
            res = -1

    if res == -2:    # On a rajouté ce morceau après, pour rajouter un choix. res est initialisé à -2, donc si on est encore à -2, c'est que le joueur n'est pas mort au début de la page.
        print("Tu arrives à un point où le chemin se divise en deux passages.")
        print("1 - Poursuivre le chemin prévu vers le point de signalisation")
        print("2 - Emprunter le passage latéral près de la paroi")

        choix: str = ""
        while choix not in ("1", "2"):
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Tape 1 ou 2.")

        if choix == "1":
            res = 27
        elif choix == "2":
            res = 28

    if mort(gameState) == -1:
        res = -1
    return res
