def page19(gameState: dict) -> int:
    res: int = -2
    print("Tu as observé la plante, mais tu ne peux pas être certain de son identité à partir de ces seuls indices.")
    print("1 - Prendre le risque de la manger  2 - Ne pas y toucher et poursuivre ton chemin")
    choix: str = input("> ")

    if choix == "1":
        res = 20
    elif choix == "2":
        print("Tu décides de ne pas prendre de risque et tu reprends ton chemin.")
        gameState["energie"] -= 10
        res = 21
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 19

    return res
