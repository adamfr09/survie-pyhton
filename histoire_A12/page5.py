from ASCII.ascii_bateau_loin import ascii_bateau_loin


def page5(gameState: dict) -> int:
    res: int = -2
    ascii_bateau_loin()
    if "fusée de détresse" in gameState["inventaire"]:
        print("Le bateau est très loin. Tu pourrais tenter d'attirer son attention avec ta fusée de détresse.")
        print("1 - Utiliser la fusée  2 - La conserver")
        choix: str = input("> ")
        if choix == "1":
            print("Tu lances la fusée, mais le bateau ne semble pas l'avoir remarquée. Tu as perdu ton seul signal de détresse. Il faudra trouver une autre solution.")
            gameState["inventaire"].remove("fusée de détresse")
            res = 8
        elif choix == "2":
            print("Tu préfères conserver la fusée pour une occasion plus favorable. Le bateau disparaît peu à peu à l'horizon.")
            res = 8
        else:
            print("Choix invalide. Saisis 1 ou 2.")
            res = 5
    else:
        print("Tu n'as pas trouvé de fusée de détresse. Le bateau s'éloigne sans te voir. Tu dois continuer à survivre.")
        res = 8

    return res
