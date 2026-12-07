from mort import mort

def page28(gameState: dict) -> int:
    res: int = -2
    print("En longeant la paroi, tu découvres un ancien mécanisme d'accès, couvert de rouille.")
    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"] or "indice_relief" in gameState["inventaire"]:
        print("Grâce aux repères observés sur l'île, tu comprends comment déplacer le loquet et débloques le passage.")
        if "acces_debloque" not in gameState["inventaire"]:
            gameState["inventaire"].append("acces_debloque")
    else:
<<<<<<< HEAD:histoire_A12/page28.py
        print("Dommage, tu n'as recueilli aucun indice sur l'île. Tu ne comprends pas le mécanisme et perds du temps à l'examiner.")
        gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 else 29
=======
        print("Dommage, tu n'as pas relevé assez d'indices sur l'île pour comprendre le mécanisme du premier coup.")
        gameState["energie"] -= 10

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        res = -1
    else:
        res = 29

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page28.py
    return res
