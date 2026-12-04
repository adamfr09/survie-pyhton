def minijeu_feu(gameState: dict) -> bool:
    """Mini-jeu dans le terminal pour allumer et entretenir un feu."""
    res: bool = False
    print("=== MINI-JEU : ALLUMER LE FEU ===")
    print("Le vent souffle fort sur la plage. Choisis le bon combustible :")
    print("1 - Feuilles vertes humides")
    print("2 - Écorce sèche et brindilles fines")
    print("3 - Gros tronc mouillé")

    choix1: str = ""
    while choix1 not in ("1", "2", "3"):
        choix1 = input("> ")
        if choix1 not in ("1", "2", "3"):
            print("Choix invalide. Tape 1, 2 ou 3.")

    if choix1 == "2":
        print("Une petite étincelle prend ! Que fais-tu maintenant ?")
        print("1 - Souffler doucement en protégeant la flamme avec tes mains")
        print("2 - Souffler très fort d'un coup")

        choix2: str = ""
        while choix2 not in ("1", "2"):
            choix2 = input("> ")
            if choix2 not in ("1", "2"):
                print("Choix invalide. Tape 1 ou 2.")

        if choix2 == "1":
            print("Bravo ! Le feu prend vigoureusement.")
            res = True
        else:
            print("Le souffle éteint la braise...")
    else:
        print("Impossible d'enflammer ce bois.")

    return res