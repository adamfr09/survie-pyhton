from ASCII.ascii_bateau_loin import ascii_bateau_loin
from OUTILS.confort_jeu import passer_suite

def page5(gameState: dict) -> int:
    res: int = -2
    passer_suite() #Le joueur doit appuyer sur entrée pour afficher la suite de l'histoire ce qui permet d'aérer le texte.
    print("Un bateau passe au large l'île.")
    ascii_bateau_loin()
    if "fusée de détresse" in gameState["inventaire"]:
        print("Le bateau est très loin. Tu pourrais tenter d'attirer son attention avec ta fusée de détresse.")
        print("1 - Utiliser la fusée  2 - La conserver")
        choix: str = ""
        while choix not in ("1", "2"):
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")

        if choix == "1":
            print("Tu lances la fusée, mais le bateau ne semble pas l'avoir remarquée. Tu as perdu ton seul signal de détresse ; il faudra trouver un autre moyen d'être secouru.")
            gameState["inventaire"].remove("fusée de détresse")
        else:
            print("Tu conserves ta fusée pour une occasion plus favorable. Le bateau disparaît à l'horizon, mais tu gardes ton moyen de signalisation.")
    else:
        print("Dommage, tu n'as pas récupéré de fusée de détresse. Le bateau s'éloigne sans te voir ; tu devras compter sur une autre solution.")
    res = 8
    return res
