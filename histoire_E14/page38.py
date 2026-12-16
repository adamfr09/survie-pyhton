from OUTILS.confort_jeu import passer_suite

def page38(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("=== FIN : LE SIGNAL PERDU ===")
    print("Tu attends longtemps, mais aucun bateau ne répond à ton signal.")
    print("La lumière ou la fumée n'a pas été assez visible au-dessus de la mer. Épuisé, tu n'as plus la force de tenter quoi que ce soit.")
    print("Ton aventure s'achève sur cette île, sans pouvoir rendre ton projet d'IMAMI.")
    res = -1
    return res
