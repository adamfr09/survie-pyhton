def page15(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 2 ===")
    print("Le soleil revient après la tempête. Grâce à ton abri, tu as pu passer la nuit au sec.")
    print("La mer agitée a rejeté de nouveaux débris sur le rivage.")
    print("1 - Fouiller les débris  2 - Explorer les hauteurs de l'île")
    choix: str = input("> ")

    if choix == "1":
        res = 17
    elif choix == "2":
        res = 18
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 15

    return res
