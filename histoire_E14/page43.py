def page43(gameState: dict) -> int:
    res: int = -2
    print("=== RETOUR À LA TERRE ===")
    print("Le bateau approche du port. Des personnes attendent sur le quai pour accueillir les rescapés.")
    print("Avant de descendre, le capitaine te demande si tu souhaites transmettre quelque chose au sujet de l'île.")

    # # La boucle redemande une réponse tant que le choix ne fait pas partie des options.
    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Donner les informations que tu as recueillies")
        print("2 - Garder cette aventure pour toi, pour le moment")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        res = 44
    else:
        res = 45
    return res
