from mort import mort

def page24(gameState: dict) -> int:
    res: int = -2

    print("=== JOUR 3 ===")
    print("Troisième matin sur l'île. Tu dois choisir ton axe d'action pour aujourd'hui :")
    print("1 - Monter vers la falaise et le cap pour tenter d'envoyer un signal")
    print("2 - Rejoindre le littoral et les courants pour préparer un départ en mer")

    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ")
        if choix not in ("1", "2"):
            print("Choix invalide. Tape 1 ou 2.")

    if choix == "1":
        res = 25
    elif choix == "2":
        res = 26

    mort(gameState)
    return res
