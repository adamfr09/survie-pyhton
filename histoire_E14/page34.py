from OUTILS.mort import mort

def page34(gameState: dict) -> int:
    res: int = -2

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit près de la mer.")
    gameState["energie"] -= 10

    if mort(gameState):
        res = -1
    else:
        gameState["jour"] = 4
        res = 35
    
    return res
