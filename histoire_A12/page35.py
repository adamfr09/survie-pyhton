def page35(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 4 — LE DÉNOUEMENT ===")
    print("Quatrième matin sur l'île. Après plusieurs jours d'efforts, tu dois tenter ta chance.")
    print("1 - Envoyer un signal de détresse")
    print("2 - Prendre la mer sur ton embarcation")
    print("Tu peux envoyer un signal avec une fusée de détresse, ou avec un briquet si tu as préparé un emplacement adapté.")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        peut_signal: bool = (
            "fusée de détresse" in gameState["inventaire"]
            or ("briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"])
        )
        if peut_signal:
            res = 36
        else:
            print("Tu n'as pas le matériel nécessaire pour envoyer un signal efficace.")
            res = 35
    else:
        if "radeau_pret" in gameState["inventaire"] or "radeau_fragile" in gameState["inventaire"]:
            res = 39
        else:
            print("Ton embarcation n'est pas encore construite. Tu dois choisir une autre solution.")
            res = 35

    return res
