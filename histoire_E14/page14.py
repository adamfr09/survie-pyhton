from OUTILS.confort_jeu import passer_suite

def page14(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    print("=== FIN : SEUL SUR L'ÎLE ===")
    print("La tempête t'a surpris sans abri. Malgré tes recherches, tu n'as trouvé aucun remède ni kit de soin.")
    print("Ta fièvre s'est aggravée et tu n'as plus la force de continuer.")
    print("Tu meurs tragiquement, seul sur l'île.")
    gameState["vie"] = 0
    res = -1
    return res
