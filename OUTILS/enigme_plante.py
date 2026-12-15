def enigme_plante(gameState: dict) -> bool:
    """Énigme fictive d'observation botanique, sans valeur d'identification réelle."""
    res: bool = False
    print("=== ÉNIGME : LA PLANTE AUX FLEURS VIOLETTES ===")
    print("- Les feuilles sont dentelées et dégagent une odeur mentholée.")
    print("- La sève est claire.")
    print("- Des insectes se posent sur les feuilles.")
    print("1 - Récupérer la plante pour l'étudier de plus près")
    print("2 - Ne pas prendre de risque")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        res = True
    return res
