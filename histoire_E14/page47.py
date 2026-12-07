def page47(gameState: dict) -> int:
    res: int = -2
    print("Tu commences à écrire ton récit. Tu notes les rencontres, les erreurs, les découvertes et les choix qui ont changé le cours de ton aventure.")
    print("En relisant tes notes, tu comprends que tu as appris à observer, à réfléchir et à demander de l'aide quand il le fallait.")
    gameState["a_ecrit_son_recit"] = True
    res = 49
    return res
