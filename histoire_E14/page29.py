from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page29(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("Le jour décline sur les hauteurs de la falaise. Tu fais le point sur tes préparatifs.")

    # Le passage débloqué à la page précédente évite de perdre du temps à chercher un détour.
    if "acces_debloque" in gameState["inventaire"]:
        print("Le passage que tu as débloqué te permet de rejoindre rapidement le campement. Ce qui te permet d'économiser de l'énergie, bien utile dans cette fin d'aventure.")
        gameState["energie"] -= 5
    else:
        print("Tu dois contourner les rochers pour rejoindre le campement.")
        gameState["energie"] -= 7
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = 33

    if mort(gameState):
        res = -1
    return res
