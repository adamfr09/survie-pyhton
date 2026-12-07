from mort import mort

def page11(gameState: dict) -> int:
    res: int = -2

    print("Sans chaussures, la morsure du serpent te paralyse rapidement.")
    print("Seul au milieu des ronces à la tombée de la nuit, tu perds connaissance...")
    res = -1

    mort(gameState)
    return res
