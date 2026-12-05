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
        "jour": 1,
    }
    print(f"Bienvenue, {nom} ! Après un naufrage, tu échoues sur une île inconnue. Tu es épuisé et tu n'as presque plus de réserves. Il va falloir t'organiser pour survivre.")
    print(f"Énergie : {gameState['energie']} | Vie : {gameState['vie']}")
    return gameState
