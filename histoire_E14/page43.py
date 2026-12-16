def page43(gameState: dict) -> int:
    res: int = -2
    print("=== RETOUR À LA TERRE ===")
    print("Le bateau approche du port.")
    print("En descendant, le capitaine te demande si tu souhaites transmettre quelque chose au sujet de l'île.")

    choix: str = ""
    while choix not in ("1", "2"):
        print("1 - Tu ne l'ecoutes pas et tu fait que repeter que tu es le meilleur codeur de la planete.")
        print("2 - Tu racontre tes quelques jours en mode nightmare.")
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
