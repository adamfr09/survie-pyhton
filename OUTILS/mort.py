def mort(gameState: dict) -> bool:
    res : bool = False

    vie: int = gameState["vie"]
    energie: int = gameState["energie"]
    if vie <= 0 and energie <= 0 :
        print("Vie : 0 , Énergie : 0")
        print("Tu n'as plus de vie ni d'énergie. La partie est terminée.")
        res = True
    elif vie<= 0 and energie > 0:
       print("Vie : 0")
       print("Tu n'as plus de vie. La partie est terminée.")
       res = True
    elif energie <= 0 and vie > 0:
        print("Vie :", vie,  "Énergie :", energie)
        print("Tu n'as plus assez d'énergie pour continuer. La partie est terminée.")
        res = True
    elif vie <= 20 or energie <= 20 :
        print("Vie :", vie,  "Énergie :", energie)
        print("Tu es très faible. Fais attention à tes ressources.")
        
    return res

# Si le joueur n'a plus de vie ou d'énergie, la fonction retourne True pour terminer la partie
# Sinon elle retourne False pour continuer le jeu 