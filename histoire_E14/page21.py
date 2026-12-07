from mort import mort

def page21(gameState: dict) -> int:
    res: int = -2

    print("La fin de la deuxième journée approche près du rivage.")
    if "canne à peche" in gameState["inventaire"]:
        print("Grâce à ta canne à pêche, tu attrapes de quoi te nourrir avant la nuit.")
        gameState["faim"] += 15
    else:
        print("Dommage, tu n'as pas de canne à pêche pour assurer facilement un repas ce soir.")
        gameState["faim"] -= 15

    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["faim"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 23

    mort(gameState)
    return res
