numeros = [1, 2, 3, 4, 5]

# Criando uma lista com for e append()
quadrados = []
for numero in numeros:
    quadrados.append(numero ** 2)
print("Quadrados com for:", quadrados)

# A compreensão de listas coloca a expressão antes do for.
quadrados = [numero ** 2 for numero in numeros]
print("Quadrados com compreensão:", quadrados)

# O if no final seleciona os itens que entram na nova lista.
pares = [numero for numero in numeros if numero % 2 == 0]
print("Números pares:", pares)

# Também é possível filtrar e transformar na mesma expressão.
quadrados_dos_pares = [numero ** 2 for numero in numeros if numero % 2 == 0]
print("Quadrados dos pares:", quadrados_dos_pares)
