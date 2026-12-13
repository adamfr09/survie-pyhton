def page22(gameState: dict) -> int:
    res: int = -2
    print("Il va bientôt faire nuit. Tu regagnes ton campement.")
    gameState["energie"] -= 10
    if gameState.get("malade", False):
        print("Dommage, tu es toujours malade. La descente te demande davantage d'efforts et te coûte des points de vie.")
        gameState["vie"] -= 10

    else:
        print("Tu regagne le campement sans difficulté, tu depense juste un peu d'énergie.")
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    res = -1 if gameState["energie"] <= 0 or gameState["vie"] <= 0 else 23
    return res
