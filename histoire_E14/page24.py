from mort import mort

def page24(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 3 ===")
    print("Troisième matin sur l'île. Tu dois choisir une stratégie pour tenter de quitter l'île.")
    print("1 - Rejoindre la falaise pour préparer un signal de détresse")
    print("2 - Longer le littoral pour construire une embarcation")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
<<<<<<< HEAD:histoire_A12/page24.py
            print("Choix invalide. Saisis 1 ou 2.")
    res = 25 if choix == "1" else 26
=======
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        res = 25
    elif choix == "2":
        res = 26

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page24.py
    return res
