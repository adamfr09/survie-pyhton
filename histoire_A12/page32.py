def page32(gameState: dict) -> int:
    res: int = -2

    print("La nuit tombe sur le littoral. Ton embarcation repose près du rivage pour demain.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 34

    return res