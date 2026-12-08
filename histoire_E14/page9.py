from mort import mort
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

    if mort(gameState) == -1:
        res = -1
    return res
