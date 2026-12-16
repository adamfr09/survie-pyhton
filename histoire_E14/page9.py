from OUTILS.mort import mort
from ASCII.ascii_clairiere import ascii_clairiere

def page9(gameState: dict) -> int:
    res: int = -2

    ascii_clairiere()
    print("Au cœur de la forêt, tu découvres des piquets de bois plantés dans le sol.")
    print("Un autre naufragé a vécu ici avant toi ! Tu repères des marques vers le nord.")
    if "indice_cote" not in gameState["inventaire"]:
        gameState["inventaire"].append("indice_cote")
    gameState["energie"] -= 10
    print("Le soleil décline : tu rentres vers la plage pour la nuit.")
    res = 8

    if mort(gameState):   # Cette fonction permet de vérifier que le joueur a encore assez de vie pour continuer la partie. Si ce n'est pas le cas, le res est modifié pour conduire à la fin de la partie grâce au if.
        res = -1
    return res
