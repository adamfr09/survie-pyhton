def page36(gameState: dict) -> int:
    res: int = -2
    print("Tu déclenches ton signal en direction du large et scrutes l'horizon.")
    if "fusée de détresse" in gameState["inventaire"]:
        gameState["inventaire"].remove("fusée de détresse")
        print("La fusée s'élève dans le ciel et illumine brièvement l'horizon.")
        res = 37
    elif "briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"]:
        print("Le feu que tu as préparé produit une colonne de fumée visible depuis le large.")
        res = 37
    else:
        print("Le signal est trop faible pour être repéré depuis la mer.")
        res = 38
    return res
