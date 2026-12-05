from ASCII.ascii_choix_parcours import ascii_choix_parcours


def page7(gameState: dict) -> int:
    res: int = -2
    print("Après avoir marché un long moment, tu réalises que tu t'es perdu. Pour rejoindre le campement, tu peux traverser la forêt ou longer la plage.")
    ascii_choix_parcours()
    print("1 - Traverser la forêt  2 - Longer la plage")
    choix: str = input("> ")

    if choix == "1":
        if "chaussures" in gameState["inventaire"]:
            print("Tes chaussures te protègent des pierres et des épines. Tu retrouves plus rapidement le chemin du campement.")
            res = 9
        else:
            print("Sans chaussures, tu avances difficilement. Un serpent surgit des buissons et te mord. Tu parviens tout de même à rejoindre le campement.")
            gameState["vie"] -= 50
            print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
            res = 11 if gameState["vie"] <= 0 else 9
        gameState["energie"] -= 40
    elif choix == "2":
        print("Tu suis le rivage. Le trajet est plus long, mais tu évites les dangers de la forêt.")
        gameState["energie"] -= 40
        res = 10
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 7

    return res
