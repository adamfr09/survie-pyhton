def page13(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 2 ===")
    print("Tu te réveilles trempé, parcouru de frissons et fiévreux après cette nuit passée sous la pluie.")
    print("Tu dois trouver de l'aide avant que ton état ne s'aggrave.")
    print("1 - Chercher une plante dans la forêt  2 - Fouiller les débris rejetés par la tempête")
    choix: str = input("> ")

    if choix == "1":
        print("Malgré ta faiblesse, tu te diriges vers l'orée de la forêt à la recherche d'un remède.")
        res = 16
    elif choix == "2":
        print("Tu avances lentement vers le rivage. Parmi les débris, tu distingues un coffre qui pourrait contenir de quoi te soigner.")
        res = 17
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 13

    return res
