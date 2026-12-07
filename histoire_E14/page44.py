def page44(gameState: dict) -> int:
    res: int = -2
    print("Tu partages tes observations avec le capitaine.")
    if "carte_navigation" in gameState["inventaire"]:
        print("La carte retrouvée dans le coffre complète tes explications. L'équipage pourra mieux repérer cette zone.")
    if "indice_cote" in gameState["inventaire"] or "indice_maree" in gameState["inventaire"] or "indice_relief" in gameState["inventaire"]:
        print("Tes différents repères permettent de décrire plusieurs endroits importants de l'île.")
    else:
        print("Même sans notes précises, ton témoignage aidera les marins à connaître les difficultés de cette zone.")
    gameState["informations_transmises"] = True
    res = 46
    return res
