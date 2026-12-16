from OUTILS.statut import statut

def menu() -> dict:
    """Prépare une nouvelle partie et retourne l'état initial du joueur."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Comment t'appelles-tu ? ").strip()
    while not nom:
        print("Entre un prénom ou un nom pour commencer l'aventure.")
        nom = input("> ").strip()

    gameState: dict = {
        "nom": nom,
        "energie": 70,
        "vie": 60,
        "inventaire": [],
        "malade": False,
        "recit": False,
        "jour": 1,
    }
    print("Bienvenue,", nom, "! Après un naufrage, tu échoues sur une île inconnue. Tu es épuisé et tu n'as presque plus de réserves. Il va falloir t'organiser pour survivre.")
    print("Sur cette île, chaque action que tu fais te coûte de l'énergie et parfois de la vie. Il faudra donc faire attention à tes choix pour ne pas mourir avant d'avoir trouvé un moyen de quitter l'île.")
    print("Economise toi, tout en te protégeant et cherchant à quitter l'île. Bonne chance !")
    statut(gameState)
    return gameState
