# Uma lista usa colchetes, como ["uva", "banana"], e é mutável.
# Você pode substituir, adicionar ou remover itens depois de criá-la.
# Uma tupla é escrita normalmente com parênteses, como ("uva", "banana").
# Ela é imutável, com posições fixas para os itens definidos na criação.
frutas = ("uva", "banana", "uva", "pera")
print("Tupla:", frutas)
print("Quantidade de itens:", len(frutas))
print("Primeiro item:", frutas[0])
print("Último item:", frutas[-1])
print("Primeiros dois itens:", frutas[:2])

# Busca e contagem
print("Tem banana?", "banana" in frutas)
print("Índice da primeira uva:", frutas.index("uva"))
print("Quantidade de uvas:", frutas.count("uva"))

# Desempacotamento
coordenadas = (10, 20)
x, y = coordenadas
print(f"Coordenadas: x = {x}, y = {y}")

# A vírgula cria uma tupla de um único item.
uma_fruta = ("manga",)
print("Tupla com um item:", uma_fruta)
