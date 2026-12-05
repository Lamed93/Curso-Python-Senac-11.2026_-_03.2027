nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

if idade <= 12:
    print(f"{nome} é uma criança.")
elif idade <= 17:
    print(f"{nome} é um adolescente.")
elif idade <= 59:
    print(f"{nome} é um adulto.")
else:
    print(f"{nome} é um idoso.")