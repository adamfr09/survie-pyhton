from mort import mort

def page2(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Après avoir recuperé des objets, tu te demande maintenant ce que tu va pouvoir faire des débris en bois de ton ancien bateau.")
    print("1 - Construire un abri  2 - Faire une canne à peche")
    choix: str = input("> ")
    
    if choix == "1":
        gameState["inventaire"].append("abri")
        gameState["faim"]=60
        print("Tu as maintenant un bel abri, mais tu as perdu de l'énergie.")
        res = 4
    elif choix == "2":
        gameState["inventaire"].append("canne à peche")
        gameState["faim"]=80
        print("Tu pourra maintetant te nourrir à ta faim, quand tu prendras le temps d'aller pecher. D'ailleurs tu viens d'en attraper un que tu manges immédiatement.")
        res = 3
    else:
        print("Choix invalide.")
        res = 2 
    
    mort(gameState)
    return res
