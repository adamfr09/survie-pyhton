from mort import mort

def page14(gameState: dict) -> int:
    res: int = -2
    print("Sans abri ni remède, ta fièvre s'aggrave. Tu n'as plus assez de forces pour poursuivre.")
    print("La maladie finit par avoir raison de toi.")
    gameState["vie"] = 0
    res = -1
    return res
