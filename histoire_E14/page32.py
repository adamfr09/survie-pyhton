from OUTILS.mort import mort


def page32(gameState: dict) -> int:
    res: int = -2
    print("La nuit tombe sur ton île. Tu t'installes pour passer la nuit.")
    print("Tu te reposes, mais le froid et la fatigue te coûtent encore de l'énergie.")
    res = 34

    if mort(gameState):
        res = -1
    return res

#page 32 très classique, pour finir la journée et verifier qu'il y a assez d'energie.
