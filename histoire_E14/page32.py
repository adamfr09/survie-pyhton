from mort import mort

def page32(gameState: dict) -> int:
    res: int = -2
    print("La nuit tombe sur le littoral. Ton embarcation repose près du rivage pour demain.")
    print("Tu te reposes, mais le froid et la fatigue te coûtent encore de l'énergie.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0 or gameState["vie"] <= 0:
        print("Tu n'as plus assez de forces pour poursuivre.")
        res = -1
    else:
        res = 34
    return res
