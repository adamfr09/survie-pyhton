from OUTILS.mort import mort

def page20(gameState: dict) -> int:
    res: int = -2
    if "plante_sûre" in gameState["inventaire"]:
        print("Ton observation était la bonne. Tu utilises la plante comme remède et ta fièvre commence à retomber.")
        gameState["malade"] = False
        gameState["vie"] += 25
    else:
        print("Dommage, tu as fait le mauvais choix. La plante était toxique : tu tombes malade et ton état s'aggrave.")
        gameState["malade"] = True
        gameState["vie"] -= 35
    res = 21
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState):
        res = -1
    return res
