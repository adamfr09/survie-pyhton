from mort import mort

def page23(gameState: dict) -> int:
    res: int = -2

    print("=== NUIT 2 ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces pour le lendemain.")
    gameState["faim"] -= 10

    if "malade" in gameState and gameState["malade"]:
        print("La maladie non soignée te fait souffrir pendant la nuit.")
        gameState["vie"] -= 20

    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["vie"] <= 0 or gameState["faim"] <= 0:
        res = -1
    else:
        gameState["jour"] = 3
        res = 24

    mort(gameState)
    return res
