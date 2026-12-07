from mort import mort

def page32(gameState: dict) -> int:
    res: int = -2

    print("La nuit tombe sur le littoral. Ton embarcation repose près du rivage pour demain.")
    gameState["faim"] -= 10
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")

    if gameState["faim"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 34

    mort(gameState)
    return res
