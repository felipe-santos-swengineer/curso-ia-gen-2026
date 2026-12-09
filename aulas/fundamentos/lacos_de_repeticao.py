# O for percorre os itens de uma sequência.
frutas = ["uva", "banana", "pera"]
print("Percorrendo uma lista:")
for fruta in frutas:
    print(fruta)

# O limite final de range() fica fora da sequência.
print("Contagem de 1 a 5 com for:")
for numero in range(1, 6):
    print(numero)

# O while repete enquanto a condição for verdadeira.
print("Contagem regressiva com while:")
contador = 3
while contador > 0:
    print(contador)
    contador -= 1

# continue pula a iteração atual. break encerra o laço.
print("Pulando o 2 e parando ao chegar ao 5:")
for numero in range(1, 7):
    if numero == 2:
        continue
    if numero == 5:
        break
    print(numero)
