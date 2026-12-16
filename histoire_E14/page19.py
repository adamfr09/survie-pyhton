def page19(gameState: dict) -> int:
    res: int = -2
    if "plante_sûre" in gameState["inventaire"]:
        print("Tu as observé la plante, mais tu ne peux pas être sur de sa nature à partir de ces seuls indices.")
        print("1 - Prendre le risque de la manger  2 - Ne pas y toucher et poursuivre ton chemin")
        print("1 - Oui  2 - Non")
        choix: str = ""
        while choix not in ("1", "2"):
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")

        if choix == "1":
            print("Tu décides de tenter ta chance. Tu ne sais pas encore si cette décision t'aidera ou aggravera ton état.")
            res = 20
        else:
            print("Tu refuses de goûter une plante inconnue et poursuis tes recherches.")
            gameState["energie"] -= 10
            res = 21
            if gameState["energie"] <= 0:  #Ici il n'y a que l'énergie qui est impactée donc pas besoin d'utiliser la fonction mort.
                print("Tu es trop fatigué pour continuer et tu t'effondres sur le sol.")
                res = -1
    else:
        gameState["energie"] -= 10
        res = 21
    return res
