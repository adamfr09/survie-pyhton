from ASCII.ascii_i_coeur_imami import ascii_i_coeur_imami
def page42(gameState: dict) -> int:
    res: int = -2
    print("Tu es fan, et tu t'endors en reflechissant sur cette belle matière.")
    ascii_i_coeur_imami()
    print("Quand tu te réveilles, l'équipage t'annonce que la terre est en vue.")
    gameState["inventaire"].append("master_imami")
    res = 43
    return res
