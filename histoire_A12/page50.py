def page50(gameState: dict) -> int:
    res: int = -2
    print("=== FIN : UNE NOUVELLE CHANCE ===")
    print("Ton aventure sur l'île est terminée. Tu n'as pas tout contrôlé, mais tu as appris à faire des choix, à t'adapter et à persévérer.")
    if gameState.get("a_ecrit_son_recit"):
        print("Ton récit gardera la mémoire de cette expérience et de tout ce qu'elle t'a appris.")
    else:
        print("Tu garderas cette histoire en mémoire, même si tu préfères ne pas encore la raconter.")
    print("Merci d'avoir joué !")
    res = 0
    return res
