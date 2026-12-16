from OUTILS.mort import mort
from ASCII.ascii_coffre import ascii_coffre
from OUTILS.confort_jeu import passer_suite

def page17(gameState: dict) -> int:
    res: int = -2
    print("Parmi les débris rejetés par la tempête, tu découvres un coffre fermé par une serrure.")
    ascii_coffre()
    if "clé secrète" in gameState["inventaire"]:
        print("La clé trouvée après le naufrage correspond à la serrure. Le coffre s'ouvre.")
        print("À l'intérieur, tu trouves une carte de navigation et un nécessaire de premiers secours.")
        gameState["inventaire"].append("carte_navigation")
        gameState["inventaire"].append("kit_soin")
    else:
        passer_suite()
        print("Dommage, tu ne possèdes pas la clé qui permet d'ouvrir ce coffre. Il reste verrouillé : tu ne peux pas récupérer son contenu.")
        gameState["energie"] -= 10 #fatigue pour fouiller les debris
    res = 21
    
    if mort(gameState): 
        res = -1
    return res
