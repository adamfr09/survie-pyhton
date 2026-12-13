from mort import mort
from ASCII.ascii_coffre import ascii_coffre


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
        print("Dommage, tu n'as pas trouvé la clé qui permet d'ouvrir ce coffre. Il reste verrouillé : tu ne peux pas récupérer son contenu qui aurait pu t'être bien utile.")
        gameState["energie"] -= 10 #fatigue pour fouiller les debris
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if  gameState["vie"] <= 0 else 21 #autre methode pour decider de la suite de l'aventure en fonction des stats de l'avenure
    return res
