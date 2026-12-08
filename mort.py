def mort(gameState: dict) -> int:
    """Retourne -1 si la vie ou l'énergie est épuisée, sinon 0."""
    vie = gameState.get("vie", 0)
    energie = gameState.get("energie", 0)

    if vie <= 0:
        print(f"Vie : {vie} | Énergie : {energie}")
        print("Tu n'as plus assez de forces pour continuer. La partie est terminée.")
        return -1

    if energie <= 0:
        print(f"Vie : {vie} | Énergie : {energie}")
        print("Tu n'as plus assez d'énergie pour continuer. La partie est terminée.")
        return -1

    return 0
