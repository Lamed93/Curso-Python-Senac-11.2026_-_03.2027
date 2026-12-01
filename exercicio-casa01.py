# Criar uma calculadora utilizando
# funções onde o usuário terá que inserir
# dois valores e o operador aritmético.

import operator

ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "//": operator.floordiv,
}

def ler_valores():
    while True:
        try:
            valor1 = int(input("Digite o primeiro valor: "))
            valor2 = int(input("Digite o segundo valor: "))
            valores = [valor1, valor2]
            return valores
        except ValueError:
            print("Erro! Digite um número inteiro!")

def ler_operador():
    while True:
        try:
            operador = input("Digite o operador aritmético: ")
            if operador == "+":
                return operador
            elif operador == "-":
                return operador
            elif operador == "*":
                return operador
            elif operador == "/":
                return operador
            elif operador == "%":
                return operador
            elif operador == "//":
                return operador
        except ValueError:
            print("Erro! Digite um operador válido!")

def mostrar_resultado(operador, valores):   
    resultado = ops[lendo_operador](val1, val2)
    return resultado

print("***=== CALCULADORA PYTHON ===***")
val1, val2 = ler_valores()
print(f"Valores: {val1} e {val2}")
lendo_operador = ler_operador()
print(f"Operador: {lendo_operador}")
resultado_final = mostrar_resultado(val1, val2)
print(f"Resultado {resultado_final}")
print("*==============================*")