from OUTILS.mort import mort

def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Heureusement, tu as gardé ta canne à pêche. Tu attrapes quelques poissons et reprends de l'énergie.")
        gameState["energie"] += 15
    else:
        print("Dommage, tu n'avais pas construit de canne à pêche. Tu ne trouves qu'un fruit et tu perds de l'énergie.")
        gameState["energie"] -= 15
    res = 23
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")

    if mort(gameState):
        res = -1
    return res
