from ASCII.ascii_peche_plage import ascii_peche_plage


def page3(gameState: dict) -> int:
    res: int = -2
    ascii_peche_plage()
    print("L'après-midi s'étire. Préfères-tu pêcher pour constituer quelques réserves ou te reposer afin de reprendre des forces ?")
    print("1 - Pêcher  2 - Se reposer")
    choix: str = input("> ")

    if choix == "1":
        gameState["energie"] += 20
        if "stock_poissons" not in gameState["inventaire"]:
            gameState["inventaire"].append("stock_poissons")
        print(f"Tu attrapes plusieurs poissons et en gardes quelques-uns pour plus tard. Énergie : {gameState['energie']}. Au loin, tu aperçois un bateau.")
        res = 5
    elif choix == "2":
        gameState["energie"] -= 5
        gameState["vie"] += 20
        print(f"Tu prends le temps de te reposer. Tu récupères un peu de forces, mais tu devras bientôt trouver de quoi manger. Énergie : {gameState['energie']} | Vie : {gameState['vie']}")
        res = 8
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 3

    return res
