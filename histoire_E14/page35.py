from mort import mort

def page35(gameState: dict) -> int:
    res: int = -2

    print("=== JOUR 4 — LE DÉNOUEMENT ===")
    print("Quatrième matin sur l'île. Les options qui s'offrent à toi dépendent de ton parcours :")
    print("1 - Tenter un signal de détresse (nécessite un briquet, une fusée de détresse ou un signal préparé)")
    print("2 - Prendre la mer sur ton embarcation (nécessite un radeau prêt)")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        peut_signal: bool = (
            "briquet" in gameState["inventaire"]
            or "fusée de détresse" in gameState["inventaire"]
            or "signal_pret" in gameState["inventaire"]
        )
        if peut_signal:
            res = 36
        else:
            print("Dommage, tu n'as ni briquet, ni fusée de détresse, ni signal préparé pour lancer un appel visible.")
            res = 35
    elif choix == "2":
        peut_radeau: bool = (
            "radeau_pret" in gameState["inventaire"]
            or "radeau_fragile" in gameState["inventaire"]
        )
        if peut_radeau:
            res = 39
        else:
            print("Dommage, tu n'as pas assemblé de radeau pour tenter la traversée.")
            res = 35

    mort(gameState)
    return res
