from mort import mort

def page2(gameState: dict) -> int:
    res: int = -2
    print("         ")
    print("Après avoir récupéré quelques objets, tu observes les débris de bois de ton ancien bateau. Ils pourraient te servir à aménager un campement.")
    print("1 - Construire un abri  2 - Fabriquer une canne à pêche")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        gameState["inventaire"].append("abri")
        gameState["energie"] -= 10
        print("Tu construis un abri rudimentaire. L'effort te coûte de l'énergie, mais tu seras protégé de la pluie et du vent pendant la tempête.")
        res = 4
    elif choix == "2":
        gameState["inventaire"].append("canne à peche")
        gameState["faim"]=80
        print("Tu pourra maintetant te nourrir à ta faim, quand tu prendras le temps d'aller pecher. D'ailleurs tu viens d'en attraper un que tu manges immédiatement.")
        res = 3
    else:
        gameState["inventaire"].append("canne à pêche")
        gameState["energie"] += 10
        print("Tu fabriques une canne à pêche de fortune et attrapes un poisson. Tu gagnes de l'énergie, mais tu n'auras pas d'abri pour la nuit.")
        res = 3
    return res
