from mort import mort

def page35(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 4 — LE DÉNOUEMENT ===")
    print("Quatrième matin sur l'île. Après plusieurs jours d'efforts, tu dois tenter ta chance.")
    print("1 - Envoyer un signal de détresse")
    print("2 - Prendre la mer sur ton embarcation")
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
            print("Tu as le matériel nécessaire. Tu te prépares à envoyer ton signal.")
            res = 36
        else:
            print("Dommage, tu n'as plus le matériel nécessaire pour envoyer un signal efficace. Cette solution n'est pas possible.")
            res = 35
    else:
        if "radeau_pret" in gameState["inventaire"] or "radeau_fragile" in gameState["inventaire"]:
            res = 39
        else:
            print("Dommage, tu n'as pas réussi à construire d'embarcation. Tu ne peux pas prendre la mer.")
            res = 35
<<<<<<< HEAD:histoire_A12/page35.py
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page35.py
    return res
