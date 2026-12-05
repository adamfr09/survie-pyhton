def page20(gameState: dict) -> int:
    res: int = -2
    if "plante_sûre" in gameState["inventaire"]:
        print("Dans les règles de cette énigme fictive, ton observation était la bonne. Tu utilises la plante comme remède et ta fièvre commence à retomber.")
        gameState["malade"] = False
        gameState["vie"] += 25
    else:
        print("Tu ne reconnais pas correctement la plante. Dans cette aventure, elle se révèle toxique et te rend malade.")
        gameState["vie"] -= 35
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["vie"] <= 0:
        res = -1
    else:
        res = 21
    return res
