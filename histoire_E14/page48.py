def page48(gameState: dict) -> int:
    res: int = -2
    print("Tu choisis de ne pas raconter ton histoire tout de suite.")
    print("Tu reprends progressivement tes habitudes. Parfois, le bruit des vagues te rappelle l'île, mais tu sais maintenant que tu es en sécurité.")
    gameState["a_ecrit_son_recit"] = False
    res = 49
    return res
