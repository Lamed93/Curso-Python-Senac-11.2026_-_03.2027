placa = input("Digite a placa (ex. ABC1234)")
if len(placa) == 7 and placa[:3].isalpha() and placa[3:].isdigit():
    print("Placa válida")
else:
    print("placa inválida")