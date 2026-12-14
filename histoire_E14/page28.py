def page28(gameState: dict) -> int:
    res: int = -2
    print("En longeant la paroi, tu découvres un ancien mécanisme d'accès, couvert de rouille.")

    # La carte est une liste de listes : chaque sous-liste représente une partie de l'île. On s'est aidé de l'ia pour faire cette liste de liste
    carte_ile: list[list[str]] = [
        ["Plage", "Forêt"],
        ["Crique", "Falaise"],
    ]
    print("Tu repères rapidement les environs sur un petit schéma :")
    # Une boucle parcourt chaque rangée de la carte pour l'afficher.
    for rangee in carte_ile:
        ligne: str = " | ".join(rangee)
        print(ligne)

    # Un indice collecté pdnt l'aventure permet de comprendre le mécanisme .
    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"] or "indice_relief" in gameState["inventaire"]:
        print("Grâce a tes observations sur l'île, tu comprends comment débloquer le passage.")
        gameState["inventaire"].append("acces_debloque")
    else:
        print("Dommage, tu n'as recueilli aucun indice sur l'île. Tu ne comprends pas le mécanisme et perds du temps à l'examiner.")
        gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 29
    return res
