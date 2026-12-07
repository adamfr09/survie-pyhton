def page40(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 5 — APRÈS LE SAUVETAGE ===")
    print("Le danger est enfin derrière toi. À bord du bateau de secours, on te donne une couverture et de l'eau.")
    print("Tu regardes l'île s'éloigner. Tous les moments difficiles te reviennent en mémoire.")
    print("1 - Raconter immédiatement ton histoire à l'équipage")
    print("2 - Te reposer avant de répondre aux questions")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        print("Tu choisis de témoigner tout de suite. Tu pourras transmettre tes observations pendant que les souvenirs sont encore précis.")
        res = 41
    else:
        print("Tu préfères te reposer. Tu récupères avant de raconter ton aventure plus tard.")
        res = 42
    return res
