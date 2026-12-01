# Dicionários: Chave e Valor

# aluno = {
#     "nome" : "Carla Silva",
#     "turma": "Python-02",
#     "notas": [8.5, 7.0, 9.0]
# }

# print(aluno["nome"]) # Carla Silva
# print(aluno["notas"][0])

#

# Lista dentro de lista

# notas = [
#     [8.5, 9.0, 7.0],
#     [6.0, 10.0, 8.0],
#     [5.0, 9.0, 7.5]
# ]

# print(notas[0][1])

#

# Exibindo matriz com for

matriz = [
    [10, 20, 30],
    [40, 50, 60, 70]
]
print("Tamanho da linha: ", len(matriz))
for linha in range(len(matriz)):
    print(f"Tamanho da coluna[{linha}]: ", len(matriz[linha]))
    for coluna in range(len(matriz[linha])):
        print(f"[{linha}][{coluna}]: ", matriz[linha][coluna])

#