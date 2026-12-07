from mort import mort

def page17(gameState: dict) -> int:
    res: int = -2

    print("Parmi les débris rejetés par la tempête sur la plage, tu aperçois un coffre fermé par une serrure.")

    if "clé secrète" in gameState["inventaire"]:
        print("Tu utilises la clé secrète trouvée plus tôt : le coffre s'ouvre !")
        print("À l'intérieur, tu découvres une carte de navigation et un kit de soin.")
        if "carte_navigation" not in gameState["inventaire"]:
            gameState["inventaire"].append("carte_navigation")
        gameState["vie"] += 20
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        res = 21
    else:
        print("Dommage, tu n'as pas trouvé la clé secrète : le coffre reste verrouillé et tu perds du temps.")
        gameState["faim"] -= 10
        print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
        res = 21

    mort(gameState)
    return res
