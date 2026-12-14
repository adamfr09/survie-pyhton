def page35(gameState: dict) -> int:
    res: int = -2
    inventaire: list = gameState["inventaire"]

    # Vérification des deux moyens de quitter l'île avant de proposer un choix, pour ne pas etre bloqué
    peut_signal: bool = (
        "fusée de détresse" in inventaire
        or ("briquet" in inventaire and "signal_pret" in inventaire)
    )
    peut_tenter_radeau: bool = (
        "radeau_solide" in inventaire or "radeau_fragile" in inventaire
    )

    print("=== JOUR 4 — LE DÉNOUEMENT ===")
    print("Quatrième matin sur l'île. Après plusieurs jours d'efforts, tu dois tenter ta chance, car il n'y a plus de nourriture sur l'ile")

    # Sans aucun moyen de départ, le joueur perd directement.
    if not peut_signal and not peut_tenter_radeau:
        print("Tu n'as plus de fusée, de matériel pour un signal ni d'embarcation.")
        print("Les jours passent, seul et sans secours.")
        print("Tu meurs doucement, et tu repenses à ces bons souvenirs d'IMAMI")
        res = -1
    else:
        choix: str = ""
        # On demande le choix, mais on verifie bien que c possible en fonction de notre inventaire.
        while res == -2:
            print("1 - Envoyer un signal de détresse" + (" (possible)" if peut_signal else " (impossible)")) #ici ,les choix sont differents selon l'inventaire, mais on ne bloque pas le joueur, il peut choisir un choix impossible, mais le bloc suivant lui fait comprendre qu'il ne peut pas le faire.
            print("2 - Prendre la mer sur ton embarcation" + (" (possible)" if peut_tenter_radeau else " (impossible)"))
            choix = input("> ")

            if choix == "1":
                if peut_signal:
                    print("Tu as le matériel nécessaire. Tu te prépares à envoyer ton signal.")
                    res = 36
                else:
                    print("Tu ne disposes pas du matériel nécessaire pour cette solution.") #on ne retourne pas de res, donc le joueur peut rechoisir un choix.
            elif choix == "2":
                if peut_tenter_radeau:
                    print("Tu prends place sur ton embarcation et te prépares à partir.")
                    res = 39
                else:
                    print("Tu ne disposes pas du matériel nécessaire pour cette solution.")
            else:
                print("Choix invalide. Saisis 1 ou 2.")

    return res