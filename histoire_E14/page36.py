from mort import mort

def page36(gameState: dict) -> int:
    res: int = -2
    print("Tu déclenches ton signal en direction du large et scrutes l'horizon.")
    if "fusée de détresse" in gameState["inventaire"]:
        gameState["inventaire"].remove("fusée de détresse")
        print("La fusée s'élève dans le ciel et illumine brièvement l'horizon. Tu as utilisé ton unique fusée ; il ne te reste qu'à attendre une réponse.")
        res = 37
    elif "briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"]:
        print("Le feu que tu as préparé produit une colonne de fumée visible depuis le large. Tu dois maintenant attendre qu'un bateau la remarque.")
        res = 37
    else:
        print("Dommage, ton matériel ne permet pas de produire un signal assez visible. Personne ne semble te repérer.")
        res = 38
<<<<<<< HEAD:histoire_A12/page36.py
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page36.py
    return res
