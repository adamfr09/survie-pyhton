from mort import mort

def page27(gameState: dict) -> int:
    res: int = -2

    print("Arrivé au sommet du cap, tu repères un emplacement dégagé face à la mer.")

    if "briquet" in gameState["inventaire"] or "fusée de détresse" in gameState["inventaire"]:
        print("Tu prépares ton matériel de signalisation en surveillant la direction du vent.")
        if "signal_pret" not in gameState["inventaire"]:
            gameState["inventaire"].append("signal_pret")
    else:
        print("Dommage, tu n'as ni briquet ni fusée de détresse pour préparer un signal lumineux ou de fumée.")

    gameState["faim"] -= 10
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["faim"] <= 0:
        res = -1
    else:
        res = 29

    mort(gameState)
    return res
