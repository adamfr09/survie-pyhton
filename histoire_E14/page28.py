from mort import mort

def page28(gameState: dict) -> int:
    res: int = -2

    print("Le long de la paroi, tu tombes sur un vieux mécanisme d'accès rouillé.")

    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"]:
        print("En recoupant tes observations de l'île, tu parviens à débloquer le loquet !")
        if "acces_debloque" not in gameState["inventaire"]:
            gameState["inventaire"].append("acces_debloque")
    else:
        print("Dommage, tu n'as pas relevé assez d'indices sur l'île pour comprendre le mécanisme du premier coup.")
        gameState["faim"] -= 10

    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["faim"] <= 0:
        res = -1
    else:
        res = 29

    mort(gameState)
    return res
