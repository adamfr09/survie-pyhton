from mort import mort

def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Heureusement, tu as gardé ta canne à pêche. Tu attrapes quelques poissons et reprends de l'énergie.")
        gameState["energie"] += 15
    else:
<<<<<<< HEAD:histoire_A12/page21.py
        print("Dommage, tu n'as pas de canne à pêche. Tu ne trouves qu'un repas très maigre et perds de l'énergie.")
        gameState["energie"] -= 15
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 23
=======
        print("Dommage, tu n'as pas de canne à pêche pour assurer facilement un repas ce soir.")
        gameState["energie"] -= 15

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        res = -1
    else:
        res = 23

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page21.py
    return res
