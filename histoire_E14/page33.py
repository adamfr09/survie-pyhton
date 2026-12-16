from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page33(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit sur les hauteurs. Le froid t'attaque dès le matin.")
    gameState["energie"] -= 10

    if mort(gameState):
        res = -1
    else:
        gameState["jour"] = 4
        res = 35
    
    return res
