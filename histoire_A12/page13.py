from ASCII.ascii_fievre import ascii_fievre


def page13(gameState: dict) -> int:
    res: int = -2

    ascii_fievre()
    print("=== JOUR 2 ===")
    print("Tu te réveilles trempé, pris de violents frissons et d'une forte fièvre.")
    print("1 - Aller dans la forêt chercher une plante pour te soigner")
    print("2 - Rester allongé sur la plage pour te reposer")
    choix: str = input("> ")

    if choix == "1":
        print("Malgré ta faiblesse, tu te traînes jusqu'à l'orée de la forêt.")
        res = 16
    elif choix == "2":
        print("Tu t'allonges sur le sable humide en espérant que la fièvre passe...")
        res = 14
    else:
        print("Choix invalide.")
        res = 13

    return res