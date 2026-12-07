from mort import mort

def page29(gameState: dict) -> int:
    res: int = -2

    print("Le jour décline sur les hauteurs de la falaise. Tu fais le point sur tes préparatifs.")
    gameState["faim"] -= 10
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")

    if gameState["faim"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 33

    mort(gameState)
    return res
