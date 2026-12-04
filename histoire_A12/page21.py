def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Ta canne à pêche te permet d'attraper quelques poissons.")
        gameState["faim"] += 15
    else:
        print("Sans canne à pêche, tu ne trouves qu'un repas très maigre.")
        gameState["faim"] -= 15
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    res = -1 if gameState["faim"] <= 0 or gameState["vie"] <= 0 else 23
    return res
