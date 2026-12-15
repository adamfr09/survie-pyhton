def page43(gameState: dict) -> int:
    res: int = -2
    print("=== RETOUR À LA TERRE ===")
    print("Le bateau approche du port.")
    print("Avant de descendre, le capitaine te demande si tu souhaites transmettre quelque chose au sujet de l'île.")

    # La boucle redemande une réponse tant que le choix ne fait pas partie des options.
    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Tu ne l'ecoutes pas et tu fait que repeter que tu es le meilleur codeur de la planete.")
        print("2 - Tu racontre tes quelques jours")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        res = 44
    else:
        res = 45
    return res
