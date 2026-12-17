from ASCII.ascii_radeau import ascii_radeau
from OUTILS.confort_jeu import passer_suite

def page30(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    inventaire = gameState["inventaire"]
    print("À l'abri des vagues, tu termines ton radeau avec les cordes solides et le couteau.")
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        print("Tes efforts t'épuisent. Tu ne peux pas continuer.")
        res = -1
    else:
        passer_suite()
        gameState["inventaire"].append("radeau_solide")
        print("Tu as construit un radeau solide, il pourra flotter et te permettre de quitter l'île.")
        ascii_radeau()
        if "carte_navigation" in inventaire:
            print("La carte de navigation trouvée dans le coffre t'aide à repérer les courants, et te sera sûrement très utile si tu tentes une traversée.")
        res = 32
    return res
