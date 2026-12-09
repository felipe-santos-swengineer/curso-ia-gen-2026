# Sintaxe: lambda parâmetros: expressão
# O resultado da expressão é retornado automaticamente.
numeros = [1, 2, 3, 4, 5]

# map aplica a função a cada item.
dobros = list(map(lambda numero: numero * 2, numeros))
print("Dobros:", dobros)

# filter mantém os itens para os quais a função retorna True.
pares = list(filter(lambda numero: numero % 2 == 0, numeros))
print("Pares:", pares)

# A função em key indica qual valor usar para ordenar cada item.
produtos = [("café", 18), ("chá", 10), ("pão", 6)]
por_preco = sorted(produtos, key=lambda produto: produto[1])
print("Produtos ordenados por preço:", por_preco)
