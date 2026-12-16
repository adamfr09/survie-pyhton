from OUTILS.mort import mort
from ASCII.ascii_vue_hauteur_horizon import ascii_vue_hauteur_horizon

def page27(gameState: dict) -> int:
    res: int = -2
    print("Tu es arrivé au sommet, et tu remarques que cet endroit ferai un bon endroit pour signaler ta présence car tu es visible de loin")
    ascii_vue_hauteur_horizon()
    if "briquet" in gameState["inventaire"] or "fusée de détresse" in gameState["inventaire"]:
        print("Tu prépares un emplacement visible pour envoyer un signal dès que les conditions seront favorables.")
        gameState["inventaire"].append("signal_pret")
    else:
        print("Dommage, tu n'as ni briquet ni fusée de détresse. Tu ne peux pas préparer de signal lumineux ou de fumée ; il faudra envisager une autre façon de quitter l'île.")
    gameState["energie"] -= 10
    res = 29

    if mort(gameState):
        res = -1
    return res
