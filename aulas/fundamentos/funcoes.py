# def define uma função. Use parênteses para chamá-la.
def mostrar_boas_vindas():
    print("Bem-vindo ao curso de Python!")


# O parâmetro recebe o argumento passado na chamada.
def cumprimentar(nome="visitante"):
    print(f"Olá, {nome}!")


# return devolve um valor que pode ser guardado em uma variável.
def somar(a, b):
    return a + b


def calcular_total(preco, quantidade=1):
    return preco * quantidade


# *args reúne os argumentos posicionais extras em uma tupla.
def somar_varios(*numeros):
    return sum(numeros)


# **kwargs reúne os argumentos nomeados extras em um dicionário.
def mostrar_dados(**dados):
    for campo, valor in dados.items():
        print(f"{campo}: {valor}")


# Os nomes args e kwargs são convenções. Os asteriscos definem o comportamento.
def mostrar_pedido(cliente, *itens, **detalhes):
    print("Cliente:", cliente)
    print("Itens (tupla):", itens)
    print("Detalhes (dicionário):", detalhes)


def fatorial(numero):
    if numero < 0:
        raise ValueError("O fatorial exige um inteiro não negativo.")
    if numero == 0:  # Caso base
        return 1
    return numero * fatorial(numero - 1)


def somar_ate(numero):
    if numero < 0:
        raise ValueError("A soma exige um inteiro não negativo.")
    if numero == 0:  # Caso base
        return 0
    return numero + somar_ate(numero - 1)


mostrar_boas_vindas()
cumprimentar("Ana")
cumprimentar()

resultado = somar(3, 5)
print("Resultado da soma:", resultado)

# Argumentos posicionais seguem a ordem dos parâmetros.
print("Total com argumentos posicionais:", calcular_total(12, 3))

# Argumentos nomeados identificam o parâmetro pelo nome.
print("Total com argumentos nomeados:", calcular_total(quantidade=3, preco=12))
print("Total com quantidade padrão:", calcular_total(12))

print("Soma com *args:", somar_varios(2, 4, 6))
mostrar_dados(nome="Ana", curso="Python")

mostrar_pedido("Ana", "café", "pão", pagamento="Pix", entrega=True)

# Na chamada, * desempacota uma sequência e ** desempacota um dicionário.
itens_do_pedido = ["chá", "bolo"]
detalhes_do_pedido = {"pagamento": "cartão", "entrega": False}
mostrar_pedido("Bruno", *itens_do_pedido, **detalhes_do_pedido)

# Na recursão, a função chama a si mesma até atingir o caso base.
print("Fatorial de 5:", fatorial(5))
print("Soma dos inteiros de 1 a 5:", somar_ate(5))
