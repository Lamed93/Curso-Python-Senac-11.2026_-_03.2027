num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
operacao = input("Digite uma operação (+, -, *, /): ")

if operacao == "+":
    resultado = num1 + num2
    print(f"A soma de {num1} e {num2}, é {resultado}.")
elif operacao == "-":
    resultado = num1 - num2
    print(f"A subtração de {num1} menos {num2}, é {resultado}.")
elif operacao == "*":
    resultado = num1 * num2
    print(f"A multiplicação de {num1} por {num2}, é {resultado}.")
elif operacao == "/":
    resultado = num1 / num2
    print(f"A divisão de {num1} por {num2}, é {resultado:.2f}")
else:
    print("Operador inválido! Digite conforme a indicação.")