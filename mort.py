def mort(gameState: dict) -> int:
    """Retourne -1 si la vie ou l'énergie est épuisée, sinon 0."""
    if gameState.get("vie", 0) <= 0:
        print(f"Vie : {gameState['vie']}")
        print("Tu n'as plus assez de forces pour continuer. La partie est terminée.")
        return -1
    if gameState.get("energie", 0) <= 0:
        print(f"Énergie : {gameState['energie']}")
        print("Tu n'as plus assez d'énergie pour continuer. La partie est terminée.")
        return -1
    return 0
