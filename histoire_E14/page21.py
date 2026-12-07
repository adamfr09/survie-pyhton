from mort import mort

def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Heureusement, tu as gardé ta canne à pêche. Tu attrapes quelques poissons et reprends de l'énergie.")
        gameState["energie"] += 15
    else:
        print("Dommage, tu n'as pas de canne à pêche. Tu ne trouves qu'un repas très maigre et perds de l'énergie.")
        gameState["energie"] -= 15
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 23
    return res
