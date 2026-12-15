def page19(gameState: dict) -> int:
    res: int = -2
    print("Tu as observé la plante, mais tu ne peux pas être sur de sa nature à partir de ces seuls indices.")
    print("1 - Prendre le risque de la manger  2 - Ne pas y toucher et poursuivre ton chemin")
    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Oui  2 - Non")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        print("Tu décides de tenter ta chance. Tu ne sais pas encore si cette décision t'aidera ou aggravera ton état.")
        res = 20
    else:
        print("Tu refuses de goûter une plante inconnue et poursuis tes recherches sans ce possible remède.")
        gameState["energie"] -= 10
        res = -1 if gameState["energie"] <= 0 else 21
    return res
