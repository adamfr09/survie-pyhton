def page28(gameState: dict) -> int:
    res: int = -2
    print("En longeant la paroi, tu découvres un ancien mécanisme d'accès, couvert de rouille.")

    # # La carte est une liste de listes : chaque sous-liste représente une rangée de l'île.
    carte_ile: list[list[str]] = [
        ["Plage", "Forêt"],
        ["Crique", "Falaise"],
    ]
    print("Tu repères rapidement les environs sur un petit schéma :")
    # # Deux boucles parcourent les rangées puis les lieux de chaque rangée.
    for rangee in carte_ile:
        ligne: str = " | ".join(rangee)
        print(ligne)

    # # Un indice déjà collecté permet de comprendre le mécanisme sans hasard.
    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"] or "indice_relief" in gameState["inventaire"]:
        print("Grâce aux repères observés sur l'île, tu comprends comment déplacer le loquet et débloques le passage.")
        if "acces_debloque" not in gameState["inventaire"]:
            gameState["inventaire"].append("acces_debloque")
    else:
        print("Dommage, tu n'as recueilli aucun indice sur l'île. Tu ne comprends pas le mécanisme et perds du temps à l'examiner.")
        gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 29
    return res
