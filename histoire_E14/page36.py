from mort import mort

def page36(gameState: dict) -> int:
    res: int = -2

    print("Tu actives ton signal en direction du large et guettes l'horizon.")
    a_bon_materiel: bool = (
        "fusée de détresse" in gameState["inventaire"]
        or ("briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"])
    )

    if a_bon_materiel:
        if "fusée de détresse" in gameState["inventaire"]:
            gameState["inventaire"].remove("fusée de détresse")
            print("La fusée de détresse s'élève haut dans le ciel et illumine l'horizon !")
        else:
            print("Une épaisse colonne de fumée s'élève droit vers le ciel malgré le vent.")
        res = 37
    else:
        print("Dommage, tu n'as pas de fusée de détresse ni de préparation complète avec briquet : le signal reste trop faible.")
        res = 38

    mort(gameState)
    return res
