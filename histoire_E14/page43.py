def page43(gameState: dict) -> int:
    res: int = -2
    print("=== RETOUR À LA TERRE ===")
    print("Le bateau approche du port. Des personnes attendent sur le quai pour accueillir les rescapés.")
    print("Avant de descendre, le capitaine te demande si tu souhaites transmettre quelque chose au sujet de l'île.")
    print("1 - Donner les informations que tu as recueillies")
    print("2 - Garder cette aventure pour toi, pour le moment")
    choix: str = input("> ").strip()
    if choix == "1":
        res = 44
    elif choix == "2":
        res = 45
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 43
    return res
