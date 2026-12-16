def page44(gameState: dict) -> int:
    res: int = -2
    choix: str = ""
    print("Les gens ne te croient pas car tu as mal raconté.")
    while choix not in ("1", "2"):
            print("1 - Tu fais un meeting d'IMAMI, pour qu'il se passe quelque chose.")
            print("2 - Tu improvises un spectacle de magie.")
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")
    
            if choix == "1":
                res = 48
            else:
                res = 47
   
    return res
