# Um dicionário associa cada chave a um valor.
aluno = {"nome": "Ana", "idade": 20, "curso": "Python"}
print("Dicionário inicial:", aluno)

# Acesso por chave e valor padrão para uma chave ausente
print("Nome:", aluno["nome"])
print("Cidade:", aluno.get("cidade", "Não informada"))
print("Tem a chave 'curso'?", "curso" in aluno)

# Alteração, adição e remoção
aluno["idade"] = 21
aluno["cidade"] = "Fortaleza"
curso_removido = aluno.pop("curso")
print("Curso removido:", curso_removido)
print("Dicionário atualizado:", aluno)

# Percurso das chaves, dos valores e dos pares
print("Chaves:", list(aluno.keys()))
print("Valores:", list(aluno.values()))

for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
