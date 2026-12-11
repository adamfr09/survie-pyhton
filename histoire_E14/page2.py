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
        gameState["energie"] -= 20
        print("Tu construis un abri . L'effort te coûte de l'énergie, mais tu seras protégé de la pluie et du vent en cas de tempête.")
        res = 4
    elif choix == "2":
        gameState["inventaire"].append("canne à pêche")
        print("Tu fabriques une canne à pêche de fortune et attrapes un poisson. Tu gagnes de l'énergie, mais tu n'auras pas d'abri pour la nuit.")
        res = 3
    print(f"Vie : {gameState['vie']}")
    print(f"Énergie : {gameState['energie']}")
    return res
