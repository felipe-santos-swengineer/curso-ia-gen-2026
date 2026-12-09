texto = "  aprendendo Python  "
frase = texto.strip()

# Espaços, maiúsculas e minúsculas
print("Texto original:", repr(texto))
print("Sem espaços nas pontas:", frase)
print("Quantidade de caracteres:", len(frase))
print("Maiúsculas:", frase.upper())
print("Minúsculas:", frase.lower())
print("Iniciais maiúsculas:", frase.title())

# Índices e fatias
print("Primeiro caractere:", frase[0])
print("Último caractere:", frase[-1])
print("Primeiros dez caracteres:", frase[:10])
print("Texto invertido:", frase[::-1])

# Busca, contagem e substituição
print("Contém 'Python'?", "Python" in frase)
print("Posição de 'Python':", frase.find("Python"))
print("Quantidade de letras 'n':", frase.count("n"))
print("Começa com 'aprendendo'?", frase.startswith("aprendendo"))
print("Termina com 'Python'?", frase.endswith("Python"))
print("Substituindo 'Python' por 'IA':", frase.replace("Python", "IA"))

# Separação e junção
palavras = frase.split()
print("Lista de palavras:", palavras)
print("Palavras unidas por hífen:", "-".join(palavras))

# Formatação com f-string
horas = 1.5
print(f"Estudei {palavras[-1]} por {horas:.2f} horas.")
