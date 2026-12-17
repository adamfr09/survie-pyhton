from ASCII.abri_soleil import ascii_abri_soleil
from OUTILS.confort_jeu import passer_suite

def page15(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== JOUR 2 ===")
    print("Le soleil revient après la tempête. Grâce à ton abri, tu as passé la nuit au sec et évité de tomber malade.")
    print("Tu trouve des fruits pres de ton campement. Tu as de la chance")
    gameState["energie"] += 20
    gameState["vie"] += 20
    ascii_abri_soleil()
    print("La mer agitée a rejeté de nouveaux débris.")
    print("1 - Fouiller les débris  2 - Explorer les hauteurs de l'île")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        print("Tu consacres ton temps à fouiller le rivage parmi les débris.")
        res = 17
    else:
        print("Tu penses que les débris derrière toi sont inutiles et pars marcher")
        res = 18
    return res
