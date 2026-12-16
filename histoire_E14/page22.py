from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page22(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("Il va bientôt faire nuit. Tu regagnes ton campement.")
    gameState["energie"] -= 10
    if gameState["malade"]:
        print("Dommage, tu es toujours malade. La descente te demande davantage d'efforts et te coûte des points de vie.")
        gameState["vie"] -= 10
    else:
        print("Tu regagnes le campement sans difficulté, tu dépenses juste un peu d'énergie.")
    res = 23
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState):
        res = -1
    return res
