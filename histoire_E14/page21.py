def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Heureusement, tu as gardé ta canne à pêche. Tu attrapes quelques poissons et reprends de l'énergie.")
        gameState["energie"] += 15
    else:
        print("Dommage, tu n'avais pas construit de canne à pêche. Tu ne trouves qu'un fruit et tu perds de l'énergie.")
        gameState["energie"] -= 15
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 23
    return res
