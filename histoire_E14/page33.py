from mort import mort

def page33(gameState: dict) -> int:
    res: int = -2

    print("=== NUIT 3 ===")
    print("Tu passes la troisième nuit sur les hauteurs. Le froid t'attaque dès le matin.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState) == -1:
        res = -1
    else:
        gameState["jour"] = 4
        res = 35

    
    return res
