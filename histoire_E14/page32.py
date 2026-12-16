from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page32(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("La nuit tombe sur ton île. Tu t'installes pour passer la nuit.")
    print("Tu te reposes, mais le froid et la fatigue te coûtent encore de l'énergie.")
    res = 34

    if mort(gameState):
        res = -1
    return res
