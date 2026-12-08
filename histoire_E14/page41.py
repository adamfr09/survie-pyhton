def page41(gameState: dict) -> int:
    res: int = -2
    print("Tu racontes le naufrage, les nuits difficiles et les décisions qui t'ont permis de tenir.")
    print("L'équipage t'écoute attentivement et note les informations utiles pour prévenir d'autres naufrages.")
    if gameState.get("moyen_sortie") == "signal":
        print("Tu expliques comment ton signal a fini par être repéré depuis le large.")
    else:
        print("Tu racontes la traversée et les difficultés rencontrées avant d'apercevoir la côte.")
    gameState["recit_partage"] = True
    res = 43
    return res
