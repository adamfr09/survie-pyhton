def mort(gameState: dict) -> int:
    res : int = -2

    vie: int = gameState["vie"]
    energie: int = gameState["energie"]
    if vie <= 0 and energie <= 0 :
        print("Vie : 0 , Énergie : 0")
        print("Tu n'as plus de vie ni d'énergie. La partie est terminée.")
        res = -1
    elif vie<= 0:
       print("Vie : 0")
       print("Tu n'as plus de vie. La partie est terminée.")
       res = -1
    elif energie <= 0:
        print("Vie :", vie,  "Énergie :", energie)
        print("Tu n'as plus assez d'énergie pour continuer. La partie est terminée.")
        res = -1
    elif vie <= 20 or energie <= 20 :
        print("Vie :", vie,  "Énergie :", energie)
        print("Tu es très faible. Fais attention à tes ressources.")
        res = -2
    else:
        res = -2
    return res

#Si le joueur n'a plus de vie ou d'énergie, la fonction retourne -1 pour terminer la partie
#Sinon elle retourne -2 pour continuer le jeu 