from mort import mort

def page22(gameState: dict) -> int:
    res: int = -2
    print("Le soleil se couche sur les hauteurs de l'île. Tu regagnes ton campement.")
    gameState["energie"] -= 10
    if gameState.get("malade", False):
        print("Dommage, tu es toujours malade. La descente te demande davantage d'efforts et te coûte des points de vie.")
        gameState["vie"] -= 10
    else:
        print("Tu n'es pas malade et peux regagner le campement sans difficulté supplémentaire.")
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 23
<<<<<<< HEAD:histoire_A12/page22.py
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page22.py
    return res
