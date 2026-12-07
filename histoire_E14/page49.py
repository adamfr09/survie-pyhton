def page49(gameState: dict) -> int:
    res: int = -2
    print("=== ÉPILOGUE ===")
    if gameState.get("moyen_sortie") == "signal":
        print("Tu repenses au signal qui a attiré l'attention du bateau. Garder espoir a finalement fait la différence.")
    else:
        print("Tu repenses à la traversée. La préparation et les décisions prises au bon moment t'ont permis de rejoindre la côte.")
    if "kit_soin" in gameState["inventaire"]:
        print("Le nécessaire de premiers secours n'a pas été utilisé, mais il t'a rassuré de savoir que tu l'avais avec toi.")
    elif gameState.get("malade") is False:
        print("Tu te souviens aussi du moment où tu as réussi à surmonter la maladie et à continuer.")
    if gameState.get("informations_transmises"):
        print("Tes indications pourront peut-être aider d'autres personnes à éviter les mêmes difficultés.")
    res = 50
    return res
