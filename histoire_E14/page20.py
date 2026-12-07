from mort import mort

def page20(gameState: dict) -> int:
    res: int = -2

    if "plante_sûre" in gameState["inventaire"]:
        print("C'était bien une plante médicinale ! La fièvre retombe et tes forces reviennent.")
        gameState["malade"] = False
        gameState["vie"] += 25
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        res = 21
    else:
        print("La plante est toxique ! Des crampes violentes te saisissent.")
        gameState["vie"] -= 35
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 21

    mort(gameState)
    return res
