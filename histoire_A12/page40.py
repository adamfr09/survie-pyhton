def page40(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 5 — APRÈS LE SAUVETAGE ===")
    print("Le danger est enfin derrière toi. À bord du bateau de secours, on te donne une couverture et de l'eau.")
    print("Tu regardes l'île s'éloigner. Tous les moments difficiles te reviennent en mémoire.")
    print("1 - Raconter immédiatement ton histoire à l'équipage")
    print("2 - Te reposer avant de répondre aux questions")
    choix: str = input("> ")
    if choix == "1":
        res = 41
    elif choix == "2":
        res = 42
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 40
    return res
