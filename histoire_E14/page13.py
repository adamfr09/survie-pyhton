from OUTILS.mort import mort

def page13(gameState: dict) -> int:
    res: int = -2
    print("=== JOUR 2 ===")
    print("Tu te réveilles trempé et fiévreux après cette nuit passée sous la pluie.")
    print("Tu trouve des fruits pres de ton campement. Tu as de la chance")
    gameState["energie"] += 20
    gameState["vie"] += 20
    print("Tu dois trouver de l'aide avant que ton état ne s'aggrave.")
    print("1 - Chercher dans la forêt  2 - Fouiller les débris rejetés par la tempête")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        print("Malgré ta faiblesse, tu entres dans la forêt à la recherche de quoi te soigner.")
        res = 16
    else:
        res = 17
    return res
