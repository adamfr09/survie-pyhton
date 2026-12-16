from OUTILS.mort import mort
from ASCII.poste_observation import ascii_poste_observation
def page18(gameState: dict) -> int:
    res: int = -2
    print("En montant sur les hauteurs de l'île, tu repères un ancien poste d'observation en bois.")
    ascii_poste_observation()
    print("L'accès est en partie bloqué par d'épaisses lianes.")
    print("1 - Couper les lianes pour fouiller le poste  2 - Trouver un autre point d'observation")
    choix: str = ""
    while choix not in ("1", "2"):
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        if "couteau" in gameState["inventaire"]:
            print("Avec ton couteau, tu dégages l'entrée et récupères des cordes solides.")
            gameState["inventaire"].append("cordes_solides")
            print("Depuis le poste, tu observes les courants et les reliefs. Tu notes quelques repères utiles.")
            gameState["inventaire"].append("indice_relief")
            res = 22
        else:
            print("Dommage, tu n'as pas de couteau pour couper les lianes. Tu essaies de les enlever à la main mais tu te blesses. Le poste reste inaccessible et tu repars bredouille.")
            gameState["energie"] -= 10
            res = 21
    else:
        print("Tu marches un peu, tu te griffes dans les ronces, mais tu arrives à observer les courants et les reliefs. Tu notes quelques repères utiles.")
        gameState["inventaire"].append("indice_relief")
        gameState["energie"] -= 10
        res = 22
    
    if mort(gameState):
        res = -1
    return res
