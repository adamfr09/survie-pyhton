from mort import mort

def page15(gameState: dict) -> int:
    res: int = -2

    print("=== JOUR 2 ===")
    print("Le soleil revient après la tempête. Grâce à ta cabane, tu es en pleine forme !")
    print("La mer agitée a rejeté de nouveaux débris sur le rivage.")
    print("1 - Fouiller les nouveaux débris échoués sur la plage")
    print("2 - Partir explorer les hauteurs de l'île")
    choix: str = input("> ")

    if choix == "1":
        res = 17
    elif choix == "2":
        res = 18
    else:
        print("Choix invalide.")
        res = 15

    mort(gameState)
    return res
