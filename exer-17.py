aluno = input("Digite o nome do(a) aluno(a): ")
nota = int(input("Digite a nota do(a) aluno(a): "))

if nota >= 6:
    print(f"Aluno(a): {aluno}, aprovado com nota {nota}!")
else:
    print(f"Aluno(a) {aluno}, reprovado com nota {nota}!")