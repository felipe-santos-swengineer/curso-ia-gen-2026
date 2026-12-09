# Um conjunto (set) armazena itens únicos e não tem posições por índice.
frutas = {"uva", "banana", "uva", "pera"}
print("Conjunto sem duplicatas:", frutas)
print("Quantidade de itens:", len(frutas))
print("Tem uva?", "uva" in frutas)

# Um conjunto vazio é criado com set().
frutas_novas = set()
frutas_novas.add("manga")
frutas_novas.add("uva")
frutas.discard("pera")
print("Frutas após remover a pera:", frutas)

# Operações entre conjuntos
print("União (todos os itens):", frutas | frutas_novas)
print("Interseção (itens em comum):", frutas & frutas_novas)
print("Diferença (itens só em frutas):", frutas - frutas_novas)
print("Diferença simétrica (itens exclusivos de cada conjunto):", frutas ^ frutas_novas)

# Conversão de uma lista para um conjunto
numeros = [1, 2, 2, 3, 3]
print("Números sem duplicatas:", set(numeros))
