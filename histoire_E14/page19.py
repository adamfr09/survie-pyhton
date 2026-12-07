from mort import mort

def page19(gameState: dict) -> int:
    res: int = -2
    print("Tu as observé la plante, mais tu ne peux pas être certain de son identité à partir de ces seuls indices.")
    print("1 - Prendre le risque de la manger  2 - Ne pas y toucher et poursuivre ton chemin")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        print("Tu décides de tenter ta chance. Tu ne sais pas encore si cette décision t'aidera ou aggravera ton état.")
        res = 20
    else:
<<<<<<< HEAD:histoire_A12/page19.py
        print("Tu refuses de prendre ce risque. Tu évites de goûter une plante inconnue, mais tu dois poursuivre tes recherches sans ce possible remède.")
        gameState["energie"] -= 10
        res = -1 if gameState["energie"] <= 0 else 21
=======
        print("choix invalide.")
        res = 19

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page19.py
    return res
