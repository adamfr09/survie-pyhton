from mort import mort

def page33(gameState: dict) -> int:
    res: int = -2

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit sur les hauteurs, l'esprit tourné vers l'aube.")
    gameState["faim"] -= 10
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")

    if gameState["faim"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        gameState["jour"] = 4
        res = 35

    mort(gameState)
    return res
