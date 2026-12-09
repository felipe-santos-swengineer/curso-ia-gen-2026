frutas = ["uva", "banana", "pera"]
print("Lista inicial:", frutas)
print("Quantidade de itens:", len(frutas))

# Acesso por índice e fatiamento
print("Primeira fruta:", frutas[0])
print("Última fruta:", frutas[-1])
print("Primeiras duas frutas:", frutas[:2])

# Alteração e adição de itens
frutas[1] = "manga"
frutas.append("abacaxi")
frutas.insert(1, "laranja")
print("Lista após as alterações:", frutas)

# Busca e remoção
print("Tem manga?", "manga" in frutas)
print("Índice da manga:", frutas.index("manga"))
frutas.remove("pera")
ultima_fruta = frutas.pop()
print("Última fruta removida:", ultima_fruta)
print("Lista após as remoções:", frutas)

# Ordenação e repetição
frutas.sort()
print("Lista em ordem alfabética:", frutas)

for fruta in frutas:
    print(fruta)
