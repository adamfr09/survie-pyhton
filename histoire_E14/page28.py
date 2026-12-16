from OUTILS.mort import mort

def page28(gameState: dict) -> int:
    res: int = -2
    print("En longeant la paroi, tu découvres un ancien mécanisme d'accès, couvert de rouille.")

    # La carte est une liste de listes : chaque sous-liste représente une partie de l'île. On s'est aidé de l'ia pour faire cette liste de liste
    carte_ile: list[list[str]] = [
        ["~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~"],
        ["~", "~", "~", "=", "=", "=", "=", "=", "=", "=", "=", "~", "~"],
        ["~", "~", "=", "=", "#", "#", "#", "#", "#", "#", "=", "=", "~"],
        ["~", "=", "=", "#", "#", "#", "#", "#", "#", "#", "#", "=", "~"],
        ["~", "=", "=", "#", "#", "#", "#", "#", "#", "#", "#", "=", "~"],
        ["~", "=", "=", "#", "#", "#", "#", "#", "#", "#", "#", "=", "~"],
        ["~", "=", "=", "#", "#", "#", "#", "#", "#", "#", "#", "^", "~"],
        ["~", "=", "=", "=", "#", "#", "^", "^", "^", "^", "^", "~", "~"],
        ["~", "~", "=", "=", "=", "=", "=", "^", "^", "^", "~", "~", "~"],
        ["~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~", "~"],
    ]
    print("Tu repères rapidement les environs sur un petit schéma :")
    # Une boucle parcourt chaque rangée de la carte pour l'afficher.
    for rangee in carte_ile:
        ligne: str = " "
        for case in rangee:
            ligne += case
        print(ligne)
    print("Légende : ~  Mer | = Plage | # Forêt | ^ Falaise ")

    # Un indice collecté pendant l'aventure permet de comprendre le mécanisme .
    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"] or "indice_relief" in gameState["inventaire"]:
        print("Grâce a tes observations sur l'île, tu comprends comment débloquer le passage.")
        gameState["inventaire"].append("acces_debloque")
    else:
        print("Dommage, tu n'as recueilli aucun indice sur l'île. Tu ne comprends pas le mécanisme et perds du temps à l'examiner.")
        gameState["energie"] -= 10
    res = 29    

    if mort(gameState):
        res = -1
    return res
