def page45(gameState: dict) -> int:
    res: int = -2
    if "master_imami" in gameState["inventaire"]:
        print("Tu racontes ton histoire, et tu leur expliques comment tu as appris à coder grâce à l'IMAMI.")
        print("Ton niveau est fabuleux et tu devient le MBAPPE de l'informatique.")
        res = 46

    else: print ("Ils voit que tu es une fraude et ne veuelent plus entendre parler de toi")
    res =47
