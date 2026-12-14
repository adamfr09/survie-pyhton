def page31(gameState: dict) -> int:
    res: int = -2
    print("Avec un seul des deux outils, tu termines un radeau de fortune aux attaches fragiles.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        print("Tes efforts t'épuisent. Tu ne peux pas continuer.")
        res = -1
    else:
       gameState["inventaire"].append("radeau_fragile")
       print("Il pourra peut-être flotter, mais une traversée restera risquée. Reflechi bien avant de te lancer")
       res = 32
    return res
