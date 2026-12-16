from OUTILS.confort_jeu import passer_suite

def page40(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== JOUR 5 — APRÈS LE SAUVETAGE ===")
    print("Le danger est enfin derrière toi, et tu regardes l'île s'éloigner. ")
    print("1 - Raconter ton histoire à l'équipage")
    print("2 - Faire un cahier de vacances IMAMI qui traîne sur le bureau du capitaine")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        print("Tu choisis de témoigner tout de suite. Tu pourras transmettre tes observations pendant que les souvenirs sont précis.")
        res = 41
    else:
        print("Tu est passionné par cette matière. ")
        res = 42
    return res
