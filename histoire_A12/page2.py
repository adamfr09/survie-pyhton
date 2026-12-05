def page2(gameState: dict) -> int:
    res: int = -2
    print("Après avoir récupéré quelques objets, tu observes les débris de bois de ton ancien bateau. Ils pourraient te servir à aménager un campement.")
    print("1 - Construire un abri  2 - Fabriquer une canne à pêche")
    choix: str = input("> ")

    if choix == "1":
        gameState["inventaire"].append("abri")
        gameState["energie"] -= 10
        print("Tu assembles les planches pour construire un abri rudimentaire. Le travail t'épuise, mais tu disposes maintenant d'un endroit où te protéger.")
        res = 4
    elif choix == "2":
        gameState["inventaire"].append("canne à pêche")
        gameState["energie"] += 10
        print("Tu fabriques une canne à pêche de fortune. Tu parviens même à attraper un poisson, que tu manges aussitôt.")
        res = 3
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 2

    return res
