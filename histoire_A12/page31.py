def page31(gameState: dict) -> int:
    res: int = -2

    print("Sans équipement complet, tu tentes de stabiliser l'embarcation face aux remous.")
    gameState["vie"] -= 10
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if gameState["vie"] <= 0 or gameState["energie"] <= 0:
        res = -1
    else:
        if "radeau_fragile" not in gameState["inventaire"]:
            gameState["inventaire"].append("radeau_fragile")
        res = 32

    return res