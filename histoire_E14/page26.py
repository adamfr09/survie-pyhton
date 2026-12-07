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
            print("Dommage, tu n'as pas de couteau. Tu ne peux pas tailler correctement les pièces : l'embarcation sera fragile.")
            gameState["energie"] -= 10
            res = 31
    else:
        print("Sans outil, les pièces tiennent mal ensemble. Tu perds du temps et de l'énergie à tenter de les fixer.")
        gameState["energie"] -= 15
        res = 31
<<<<<<< HEAD:histoire_A12/page26.py
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page26.py
    return res
