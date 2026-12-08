def page35(gameState: dict) -> int:
    res: int = -2
    inventaire = gameState["inventaire"]

    # # Vérification des deux moyens de quitter l'île avant de proposer un choix.
    peut_signal: bool = (
        "fusée de détresse" in inventaire
        or ("briquet" in inventaire and "signal_pret" in inventaire)
    )
    peut_tenter_radeau: bool = (
        "radeau_pret" in inventaire or "radeau_fragile" in inventaire
    )

    print("=== JOUR 4 — LE DÉNOUEMENT ===")
    print("Quatrième matin sur l'île. Après plusieurs jours d'efforts, tu dois tenter ta chance.")

    # # Sans aucun moyen de départ, le joueur ne peut plus recommencer les mêmes choix.
    if not peut_signal and not peut_tenter_radeau:
        print("Tu n'as plus de fusée, de matériel pour un signal ni d'embarcation.")
        print("Tu comprends que tu ne réussiras pas à quitter l'île.")
        print("Les jours passent. Seul, sans secours et sans espoir, tu perds peu à peu la raison.")
        print("Tu resteras prisonnier de cette île.")
        res = -1
    else:
        choix: str = ""
        while choix not in ("1", "2"):
            print("1 - Envoyer un signal de détresse" + (" (possible)" if peut_signal else " (impossible)"))
            print("2 - Prendre la mer sur ton embarcation" + (" (possible)" if peut_tenter_radeau else " (impossible)"))
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")

        # # Un choix indisponible est refusé sans révéler le contenu d'un objet caché.
        while (choix == "1" and not peut_signal) or (choix == "2" and not peut_tenter_radeau):
            print("Tu ne disposes pas du matériel nécessaire pour cette solution.")
            choix = ""
            while choix not in ("1", "2"):
                print("1 - Envoyer un signal de détresse" + (" (possible)" if peut_signal else " (impossible)"))
                print("2 - Prendre la mer sur ton embarcation" + (" (possible)" if peut_tenter_radeau else " (impossible)"))
                choix = input("> ").strip()
                if choix not in ("1", "2"):
                    print("Choix invalide. Saisis 1 ou 2.")

        if choix == "1":
            print("Tu as le matériel nécessaire. Tu te prépares à envoyer ton signal.")
            res = 36
        else:
            print("Tu prends place sur ton embarcation et te prépares à partir.")
            res = 39

    return res
