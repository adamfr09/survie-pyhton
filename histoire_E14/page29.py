from mort import mort


def page29(gameState: dict) -> int:
    res: int = -2
    print("Le jour décline sur les hauteurs de la falaise. Tu fais le point sur tes préparatifs.")

    # # Le passage débloqué à la page précédente évite de perdre du temps à chercher un détour.
    if "acces_debloque" in gameState["inventaire"]:
        print("Le passage que tu as débloqué te permet de rejoindre rapidement le campement.")
        gameState["energie"] -= 5
    else:
        print("Tu dois contourner les rochers pour rejoindre le campement.")
        gameState["energie"] -= 10

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 33

    if mort(gameState) == -1:
        res = -1
    return res
