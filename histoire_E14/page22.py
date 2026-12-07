from mort import mort

def page22(gameState: dict) -> int:
    res: int = -2

    print("Le soleil se couche sur les hauteurs de l'île. Tu regagnes ton campement.")
    gameState["faim"] -= 10
    if "malade" in gameState and gameState["malade"]:
        print("Ta fièvre te pèse encore en redescendant.")
        gameState["vie"] -= 10

    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["faim"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 23

    mort(gameState)
    return res
