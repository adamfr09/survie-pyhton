from ASCII.ascii_forts_courants import ascii_forts_courants

def page26(gameState: dict) -> int:
    res: int = -2
    print("Près du littoral, de forts courants agitent la zone où tu veux assembler ton embarcation.")
    ascii_forts_courants()
    inventaire = gameState["inventaire"] #la variable permet de ne pas réécrire gameState["inventaire"] à chaque fois.
    cordes: bool = "cordes_solides" in inventaire
    couteau: bool = "couteau" in inventaire

    if cordes and couteau:
        print("Tu as les cordes et le couteau : tu peux construire un radeau solide. Cela te coûte de l'énergie.")
        gameState["energie"] -= 10
        res = 30

    elif cordes or couteau:
        print("Tu n'as pas les deux objets nécessaires. Tu peux seulement construire un radeau fragile. Cela te coûte de l'énergie.")
        gameState["energie"] -= 10
        res = 31
    else:
        print("Sans cordes ni couteau, les troncs se détachent. Tu perds de l'énergie, mais tu ne parviens pas à construire de radeau.")
        gameState["energie"] -= 15
        res = 32

    if gameState["energie"] <= 0:
        res = -1
    return res
