def page36(gameState: dict) -> int:
    res: int = -2
    print("Tu déclenches ton signal en direction du large et tu regardes l'horizon.")
    if "fusée de détresse" in gameState["inventaire"]:
        gameState["inventaire"].remove("fusée de détresse")
        print("La fusée s'élève dans le ciel et illumine brièvement l'horizon. Tu as utilisé ton unique fusée ; il ne te reste qu'à espérer.")
        res = 37
    elif "briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"]:
        print("Le feu que tu as préparé produit une colonne de fumée visible depuis le large. Tu dois maintenant attendre qu'un bateau la remarque.")
        res = 37
    else:
        print("Dommage, ton matériel ne permet pas de produire un signal assez visible. Personne ne semble te repérer.") #c'est un cas ou le joueur n'a vraiment pas grand chose, on lui dis qu'il-y-a quand meme un petit feu, pour avoir du suspense.
        res = 38
    return res
