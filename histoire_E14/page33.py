from mort import mort

def page33(gameState: dict) -> int:
    res: int = -2

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit sur les hauteurs, l'esprit tourné vers l'aube.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        gameState["jour"] = 4
        res = 35

    if mort(gameState) == -1:
        res = -1
    return res
