# O bloco do if é executado quando a condição é verdadeira.
idade = 18
if idade >= 18:
    print("Maior de idade.")

# Use else para tratar o caso em que a condição é falsa.
numero = 7
if numero % 2 == 0:
    print("Número par.")
else:
    print("Número ímpar.")

# if e elif são avaliados em ordem. O primeiro bloco verdadeiro é executado.
nota = float(input("Digite a nota de 0 a 10 (use ponto para decimais): "))

if nota < 0 or nota > 10:
    print("Nota fora do intervalo.")
elif nota >= 7:
    print("Aprovado.")
elif nota >= 5:
    print("Em recuperação.")
else:
    print("Reprovado.")
