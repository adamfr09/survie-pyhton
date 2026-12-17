from OUTILS.mort import mort
from ASCII.ascii_nuit_ile import ascii_nuit_ile
from OUTILS.confort_jeu import passer_suite

def page34(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit près de la mer.")
    ascii_nuit_ile()
    gameState["energie"] -= 7

    if mort(gameState):
        res = -1
    else:
        gameState["jour"] = 4
        res = 35
    
    return res
