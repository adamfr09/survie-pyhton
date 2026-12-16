from OUTILS.mort import mort
from OUTILS.confort_jeu import passer_suite

def page29(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("Le jour décline sur les hauteurs de la falaise. Tu fais le point sur tes préparatifs.")

    # Le passage débloqué à la page précédente évite de perdre du temps à chercher un détour.
    if "acces_debloque" in gameState["inventaire"]:
        print("Le passage que tu as débloqué te permet de rejoindre rapidement le campement. Ca te permet d'economiser de l'energie, bien utile dasn cette fin de parcours")
        gameState["energie"] -= 5
    else:
        print("Tu dois contourner les rochers pour rejoindre le campement.")
        gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = 33

    if mort(gameState):
        res = -1
    return res
