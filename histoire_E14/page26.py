from mort import mort

def page26(gameState: dict) -> int:
    res: int = -2

    print("Près du littoral, de forts courants agitent la zone où tu veux assembler ton embarcation.")
    print("1 - Utiliser ton couteau pour tailler les pièces et ajuster les attaches")
    print("2 - Tenter l'assemblage sans outil de coupe")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        if "couteau" in gameState["inventaire"]:
            print("Grâce à ton couteau, tu façonnes des assemblages solides malgré les vagues.")
            if "assemblage_solide" not in gameState["inventaire"]:
                gameState["inventaire"].append("assemblage_solide")
            res = 30
        else:
            print("Dommage, tu n'as pas de couteau pour tailler et ajuster proprement les pièces.")
            gameState["faim"] -= 10
            res = 31
    elif choix == "2":
        print("Tu essaies de monter l'embarcation à la force des mains dans le courant.")
        gameState["faim"] -= 15
        res = 31

    mort(gameState)
    return res
