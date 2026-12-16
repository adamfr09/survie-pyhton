from OUTILS.mort import mort

def page20(gameState: dict) -> int:
    res: int = -2
    print("Ton observation était la bonne. Tu utilises la plante comme remède et ta fièvre commence à retomber.")
    gameState["malade"] = False
    gameState["vie"] += 25
    res = 21
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState):
        res = -1
    return res
