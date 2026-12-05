def page21(gameState: dict) -> int:
    res: int = -2
    print("La fin de la deuxième journée approche. Tu rejoins le rivage pour trouver de quoi manger avant la nuit.")
    if "canne à pêche" in gameState["inventaire"]:
        print("Ta canne à pêche te permet d'attraper quelques poissons.")
        gameState["energie"] += 15
    else:
        print("Sans canne à pêche, tu ne trouves qu'un repas très maigre.")
        gameState["energie"] -= 15
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 23
    return res
