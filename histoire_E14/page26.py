def page26(gameState: dict) -> int:
    res: int = -2
    print("Près du littoral, de forts courants agitent la zone où tu veux assembler ton embarcation.")
    inventaire = gameState["inventaire"]
    possède_cordes: bool = "cordes_solides" in inventaire
    possède_couteau: bool = "couteau" in inventaire

    if possède_cordes and possède_couteau:
        print("Tu as les cordes et le couteau : tu peux construire un radeau solide.")
        res = 30
    elif possède_cordes or possède_couteau:
        print("Tu n'as pas les deux objets nécessaires. Tu peux seulement construire un radeau fragile.")
        res = 31
    else:
        print("Sans cordes ni couteau, les troncs se détachent. Tu perds de l'énergie, mais tu ne parviens pas à construire de radeau.")
        gameState["energie"] -= 15
        res = 32

    if gameState["energie"] <= 0:
        res = -1
    return res
