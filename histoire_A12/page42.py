def page42(gameState: dict) -> int:
    res: int = -2
    print("Tu t'installes à l'abri dans la cabine. Pour la première fois depuis le naufrage, tu peux fermer les yeux sans surveiller l'horizon.")
    print("Quand tu te réveilles, l'équipage t'annonce que la terre est en vue.")
    gameState["a_pris_repos"] = True
    res = 43
    return res
