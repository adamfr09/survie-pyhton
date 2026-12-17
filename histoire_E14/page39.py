from ASCII.ascii_traversee import ascii_traversee
from ASCII.ascii_radeau_plage_ville import ascii_radeau_plage_ville
from OUTILS.confort_jeu import passer_suite

def page39(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== LA TRAVERSÉE ===")
    inventaire = gameState["inventaire"] # On pose cette variable pour simplifier le code, car on va l'utiliser plusieurs fois dans ce bloc.
    if "radeau_solide" in inventaire and "carte_navigation" in inventaire:
        print("Ton radeau solide tient bon sur les vagues. Tu prends le large.")
        print("La carte trouvée dans le coffre t'aide à choisir une direction et à éviter les courants les plus dangereux.")
        ascii_traversee()
        print("Après une longue traversée, tu atteins enfin la côte, épuisé mais vivant.")
        ascii_radeau_plage_ville()
        gameState["moyen_sortie"] = "radeau"
        res = 40
    elif "radeau_solide" in inventaire and "carte_navigation" not in inventaire:
        print("Ton radeau tient bon, mais sans carte tu te perds en mer. Par miracle, tu arrives à faire demi-tour et à regagner ton île.")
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
# 1 seul chemin peut faire accéder à la victoire par le radeau, car dans la vraie vie c'est dur a mon avis