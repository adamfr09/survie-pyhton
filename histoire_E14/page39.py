from ASCII.ascii_traversee import ascii_traversee


def page39(gameState: dict) -> int:
    res: int = -2
    print("=== LA TRAVERSÉE ===")
    inventaire = gameState["inventaire"]
    if "radeau_solide" in inventaire and "carte_navigation" in inventaire:
        print("Ton radeau solide tient bon sur les vagues. Tu prends le large.")
        print("La carte trouvée dans le coffre t'aide à choisir une direction et à éviter les courants les plus dangereux.")
        ascii_traversee()
        print("Après une longue traversée, tu atteins enfin la côte, épuisé mais vivant.")
        gameState["moyen_sortie"] = "radeau"
        res = 40
    elif "radeau_solide" in inventaire and "carte_navigation" not in inventaire:
        print("Ton radeau tient bon, mais sans carte tu te perds en mer. Par miracle, tu arrives à faire demi-tour et à regagner ton ile.")
        print("Tu échoues dans ta tentative de traversée. Tu peux encore essayer d'envoyer un signal de détresse.")
        res = 35
    elif "radeau_fragile" in inventaire:
        print("Tu prends la mer sur ton radeau fragile, mais les vagues finissent par le repousser vers la plage.")
        print("Tu échoues dans ta tentative de traversée. Tu peux encore essayer d'envoyer un signal de détresse.")
        inventaire.remove("radeau_fragile")
        res = 35
    else:
        print("Tu n'as pas de radeau pour tenter la traversée.")
        res = 35
    return res
#seul 1 chemin peut faire acceder a la victoire par le radeau, car on a voulu faire plus reel. c'est tres peu probable que qqun puisse s'echapper d'une ile grace à un radeau