def page46(gameState: dict) -> int:
    res: int = -2
    print("Quelques jours plus tard, tu as retrouvé tes proches. Tu es en sécurité et tu peux enfin récupérer.")
    print("On te demande ce que tu souhaites faire de cette expérience.")
    print("1 - Écrire ton aventure pour ne jamais oublier les leçons apprises")
    print("2 - Tourner la page et reprendre doucement tes activités")
    choix: str = input("> ")
    if choix == "1":
        res = 47
    elif choix == "2":
        res = 48
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 46
    return res
