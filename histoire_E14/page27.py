from mort import mort

def page27(gameState: dict) -> int:
    res: int = -2
    print("Arrivé au sommet du cap, tu repères un endroit dégagé face à la mer.")
    if "briquet" in gameState["inventaire"] or "fusée de détresse" in gameState["inventaire"]:
        print("Tu prépares un emplacement visible pour envoyer un signal dès que les conditions seront favorables.")
        if "signal_pret" not in gameState["inventaire"]:
            gameState["inventaire"].append("signal_pret")
    else:
<<<<<<< HEAD:histoire_A12/page27.py
        print("Dommage, tu n'as ni briquet ni fusée de détresse. Tu ne peux pas préparer de signal lumineux ou de fumée ; il faudra envisager une autre façon de quitter l'île.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 else 29
=======
        print("Dommage, tu n'as ni briquet ni fusée de détresse pour préparer un signal lumineux ou de fumée.")

    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        res = -1
    else:
        res = 29

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page27.py
    return res
