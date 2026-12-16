from OUTILS.confort_jeu import passer_suite

def page43(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== RETOUR À LA TERRE ===")
    print("Le bateau approche du port.")
    print("En descendant, le capitaine te demande si tu souhaites transmettre quelque chose au sujet de l'île.")

    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Tu ne l'écoutes pas et ne fais que répéter que tu es le meilleur codeur de la planète.")
        print("2 - Tu racontes tes quelques jours en mode nightmare.")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "2":
       if gameState["recit"] == True:
        res = 48
       else:
        res = 44
    else:
        res = 45
    return res
