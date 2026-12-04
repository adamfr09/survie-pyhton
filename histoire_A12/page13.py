def page13(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 2 ===")
    print("Tu te réveilles trempé, parcouru de frissons et fiévreux après cette nuit passée sous la pluie.")
    print("1 - Chercher une plante dans la forêt  2 - Rester au campement pour te reposer")
    choix: str = input("> ")

    if choix == "1":
        print("Malgré ta faiblesse, tu te diriges vers l'orée de la forêt à la recherche d'un remède.")
        res = 16
    elif choix == "2":
        print("Tu restes allongé sur le sable humide, en espérant que la fièvre finira par passer.")
        res = 14
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 13

    return res
