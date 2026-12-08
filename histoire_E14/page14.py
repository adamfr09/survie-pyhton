def page14(gameState: dict) -> int:
    res: int = -2
    print("=== FIN : SEUL SUR L'ÎLE ===")
    print("La tempête t'a surpris sans abri. Malgré tes recherches, tu n'as trouvé aucun remède ni kit de soin.")
    print("Ta fièvre s'aggrave et tu n'as plus la force de continuer.")
    print("Les jours passent sans secours. Tu restes seul sur l'île, jusqu'à perdre tout espoir.")
    gameState["vie"] = 0
    res = -1
    return res
