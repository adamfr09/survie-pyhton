from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page20(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    print("Ton observation était la bonne. Tu utilises la plante comme remède et ta fièvre commence à retomber.")
    gameState["malade"] = False
    gameState["vie"] += 25
    res = 21
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState):
        res = -1
    return res
