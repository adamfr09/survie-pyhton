from ASCII.ascii_choix_parcours import ascii_choix_parcours
from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page7(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    print("Après avoir marché un long moment, tu réalises que tu t'es trop éloigné.")
    print("Pour rejoindre le campement, tu peux traverser la forêt ou longer la plage.")
    ascii_choix_parcours()

    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Traverser la forêt  2 - Longer la plage")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        if "chaussures" in gameState["inventaire"]:
            print("Tes chaussures te protègent des pierres et des épines. Tu rejoins le campement sans te blesser.")
        else:
            print("Dommage, tu n'as pas de chaussures. Le passage dans la forêt te blesse et te fait perdre beaucoup de vie.")
            gameState["vie"] -= 50
        gameState["energie"] -= 40
        if gameState["vie"] <= 0 or gameState["energie"] <= 0:      #Autre méthode que la fonction mort pour vérifier que le joueur est encore en vie
            res = 11
        else:
            res = 9
    else:
        print("Tu longes la plage. Le trajet est plus long et te coûte de l'énergie, mais tu évites les blessures et les dangers de la forêt.")
        gameState["energie"] -= 40
        res = 10
        if mort(gameState):
            res = -1

    return res
