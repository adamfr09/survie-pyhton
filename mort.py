def mort(gameState: dict) -> int:
    """Retourne -1 si la vie ou l'énergie est épuisée, sinon 0."""
    # Compatibilité avec une ancienne sauvegarde utilisant encore la clé "faim".
    if "energie" not in gameState and "faim" in gameState:
        gameState["energie"] = gameState["faim"]

    if gameState.get("vie", 0) <= 0:
        print(f"Vie : {gameState.get('vie', 0)}")
        print("Tu n'as plus assez de forces pour continuer. La partie est terminée.")
        return -1
    if gameState.get("energie", 0) <= 0:
        print(f"Énergie : {gameState['energie']}")
        print("Tu n'as plus assez d'énergie pour continuer. La partie est terminée.")
        return -1
    return 0
