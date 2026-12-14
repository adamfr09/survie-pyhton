def page26(gameState: dict) -> int:
    res: int = -2
    print("Près du littoral, de forts courants agitent la zone où tu veux assembler ton embarcation.")
    if "cordes_solides" in gameState["inventaire"]:
        print("Les cordes solides récupérées plus tôt te permettent d'attacher fermement les troncs.")
        gameState["inventaire"].append("assemblage_solide")
        res = 30
    else:
        print("Sans cordes, les troncs se détachent. Tu perds de l'énergie à essayer, mais tu ne parviens pas à construire de radeau.")
        gameState["energie"] -= 15
        res = 32
    if gameState["energie"] <= 0:
        res = -1
    return res
