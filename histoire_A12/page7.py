from ASCII.ascii_choix_parcours import ascii_choix_parcours

def page7(gameState: dict) -> int:
    res: int = -2

    print("Tu as beaucoup marché et tu t'es perdue. Soit tu coupes par la forêt pour rentrer au campement, soit tu rentres par la plage.")
    print("1 - Forêt  2 - Plage")
    ascii_choix_parcours()
    choix: str = input("> ")
    
    if choix == "1":
        if "chaussures" in gameState["inventaire"]:
            print("Tu as choisi de couper par la forêt. Heureusement, tu as des chaussures qui t'ont protégé et tu arrives à rentrer au campement plus rapidement.")
            res = 9
        else:
            print("Tu as choisi de couper par la forêt. Malheureusement, tu n'as pas de chaussures, un serpent surgit des buissons et te mord.")
            gameState["vie"] -= 50
            print(f"Vie : {gameState['vie']}     Faim : {gameState['faim']}")
            if gameState["vie"] <= 0:
                res = 11
            else:
                res = 9
<<<<<<< HEAD
=======
        elif choix == "2":
            res = 10
>>>>>>> e02a833c0cd75cce478d238f3c892792c1b3f55e
        gameState["faim"] -= 40
        
    elif choix == "2":
        print("Tu as choisi de rentrer par la plage.")
        res = 10
        gameState["faim"] -= 40
        
    else:
        print("Choix invalide.")
        res = 7

    return res