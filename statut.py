def statut(gameState: dict) -> None:
	print("=== Statistiques du joueur ===")
	print(f"Énergie : {gameState['energie']}")
	print(f"Vie : {gameState['vie']}")
	print("Inventaire :")

	if gameState['inventaire']:
		for objet in gameState['inventaire']:
			print(f"- {objet}")
	else:
		print("- Vide")
