idade = int(input("Digite sua idade: "))
doc = input("Possui documento? (sim/não): ")

if (idade >= 18) and (doc == "sim"):
    print("Entrada permitida!")
else:
    print("Não é permitido entrar!")
    print("Menor de idade/sem documento.")