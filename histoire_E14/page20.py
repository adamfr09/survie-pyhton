from mort import mort

def page20(gameState: dict) -> int:
    res: int = -2
    if "plante_sûre" in gameState["inventaire"]:
        print("Dans les règles de cette énigme fictive, ton observation était la bonne. Tu utilises la plante comme remède et ta fièvre commence à retomber.")
        gameState["malade"] = False
        gameState["vie"] += 25
    else:
        print("Dommage, tu as fait le mauvais choix. La plante se révèle toxique dans cette aventure : tu tombes malade et ton état s'aggrave.")
        gameState["malade"] = True
        gameState["vie"] -= 35
<<<<<<< HEAD:histoire_A12/page20.py
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["vie"] <= 0:
        res = -1
    else:
        res = 21
=======
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 21

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page20.py
    return res
