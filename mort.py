def mort(gameState : dict) -> str:
    res : bool = False
    if gameState["vie"] <= 0 or gameState["faim"] <= 0:
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        if gameState["vie"] <= 0:
            print("Tu es mort de tes blessures.")
        elif gameState["faim"] <= 0:
            print("Tu es mort de faim.")
    res = True

    return res   
