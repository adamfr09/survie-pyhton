from ASCII.ascii_coffre import ascii_coffre


def page17(gameState: dict) -> int:
    res: int = -2
    print("Parmi les débris rejetés par la tempête, tu découvres un coffre fermé par une serrure.")
    ascii_coffre()
    if "clé secrète" in gameState["inventaire"]:
        print("La clé trouvée après le naufrage correspond à la serrure. Le coffre s'ouvre.")
        print("À l'intérieur, tu trouves une carte de navigation et un nécessaire de premiers secours.")
        if "carte_navigation" not in gameState["inventaire"]:
            gameState["inventaire"].append("carte_navigation")
        if "kit_soin" not in gameState["inventaire"]:
            gameState["inventaire"].append("kit_soin")
        gameState["vie"] += 20
    else:
        print("Dommage, tu n'as pas trouvé la clé qui permet d'ouvrir ce coffre. Il reste verrouillé : tu ne peux pas récupérer son contenu.")
        gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 21
    return res
