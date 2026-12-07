from mort import mort

def page14(gameState: dict) -> int:
    res: int = -2

    print("Sans abri ni remède, ta fièvre monte dangereusement.")
    print("Ton corps épuisé ne lutte plus. La maladie finit par t'emporter...")
    gameState["vie"] = 0
    res = -1

    mort(gameState)
    return res
