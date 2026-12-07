def mort(gameState : dict) -> str:
    res : int = -2
    if gameState["vie"] <= 0:
        print(f"Vie : {gameState['vie']}")
        print("Tu es mort. La partie est terminée.")
        res = -1
    elif gameState["energie"] <= 0:
        print(f"energie : {gameState['energie']}")
        print("Tu es mort de faim. La partie est terminée.")
        res = -1
    else:
        res=0
    return res   