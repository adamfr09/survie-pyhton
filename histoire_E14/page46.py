def page46(gameState: dict) -> int:
    res: int = -2
    print("Quelques jours plus tard, tu as retrouvé tes proches. Tu es en sécurité et tu peux enfin récupérer.")

    # # Les choix précédents sont conservés et influencent le bilan de l'aventure.
    if gameState.get("a_pris_repos", False):
        print("Le repos pris à bord t'a aidé à reprendre des forces.")
    if gameState.get("recit_partage", False):
        print("Le fait d'avoir raconté ton histoire t'a permis de mettre des mots sur cette expérience.")
    if gameState.get("informations_transmises", False):
        print("Les informations transmises au capitaine pourront aider de futurs navigateurs.")

    # # On contrôle la saisie pour éviter de revenir sur la page après une faute de frappe.
    choix: str = ""
    while choix not in ("1", "2"):
        print("On te demande ce que tu souhaites faire de cette expérience.")
        print("1 - Écrire ton aventure pour ne jamais oublier les leçons apprises")
        print("2 - Tourner la page et reprendre doucement tes activités")
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        res = 47
    else:
        res = 48
    return res
