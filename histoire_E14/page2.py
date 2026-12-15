from mort import mort
# on a fait une fonction mort, qui verifie si le joueur a assez d'energie et de vie. on l'utilise dans les pages ou on perd de l'energie ou de la vie. 

def page2(gameState: dict) -> int:
    res: int = -2
    print("         ")
    print("Après avoir récupéré quelques objets, tu observes les débris de bois de ton ancien bateau. Ils pourraient te servir à aménager un campement.")
    print("1 - Construire un abri  2 - Fabriquer une canne à pêche")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        gameState["inventaire"].append("abri")
        gameState["energie"] -= 20   #cette notation -= ou += permet de modifier la variable et de vrmt faire une histoire complète , avec les choix qui se traduisent par ce changement de valeur. si on donnait juste une valeur, ca n'aurait pas de sens car les choix n'aurait plus d'important au fil de l'histoire
        print("Tu construis un abri . L'effort te coûte de l'énergie, mais tu seras protégé de la pluie et du vent en cas de tempête.")
        res = 4
    elif choix == "2":
        gameState["inventaire"].append("canne à pêche")
        print("Tu fabriques une canne à pêche de fortune et attrapes un poisson. Tu gagnes de l'énergie, mais tu n'auras pas d'abri pour la nuit.")
        res = 3
    print(f"Vie : {gameState['vie']}")            #le f permet d'afficher ce qu'il y a entre crochets comme la valeur d'une variable.
    print(f"Énergie : {gameState['energie']}")
    return res
