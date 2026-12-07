from mort import mort

def page15(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 2 ===")
    print("Le soleil revient après la tempête. Grâce à ton abri, tu as passé la nuit au sec et évité de tomber malade.")
    print("La mer agitée a rejeté de nouveaux débris sur le rivage.")
    print("1 - Fouiller les débris  2 - Explorer les hauteurs de l'île")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        print("Tu consacres ton temps à fouiller le rivage parmi les débris.")
        res = 17
    else:
<<<<<<< HEAD:histoire_A12/page15.py
        print("Tu laisses les débris derrière toi et prends le chemin des hauteurs.")
        res = 18
=======
        print("Choix invalide.")
        res = 15

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page15.py
    return res
