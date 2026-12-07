from mort import mort

def page31(gameState: dict) -> int:
    res: int = -2
    print("Sans équipement complet, tu tentes de stabiliser l'embarcation face aux remous.")
    gameState["vie"] -= 10
    gameState["energie"] -= 10
    if gameState["vie"] <= 0 or gameState["energie"] <= 0:
        print("Tes efforts t'épuisent et tes blessures deviennent trop importantes. Tu ne peux pas continuer.")
        res = -1
    else:
        if "radeau_fragile" not in gameState["inventaire"]:
            gameState["inventaire"].append("radeau_fragile")
        print("Tu parviens à terminer un radeau de fortune, mais ses attaches restent fragiles. Il pourra peut-être flotter, sans garantir une traversée sûre.")
        res = 32
<<<<<<< HEAD:histoire_A12/page31.py
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page31.py
    return res
