# # 1. Verifique se um número é positivo, negativo ou zero.
# numero = int(input("Digite um número: "))
# if numero>0:
#     print("Número Positivo")
# elif numero < 0:
#     print("Número Negativo")
# else:
#     print("Número é zero")


# # 2. Determine se um número é par ou ímpar.
# numero = int(input("Digite um número: "))
# if numero % 2 == 0:
#     print("Par")
# else:
#     print("Ímpar")

# # 3. Peça a idade de uma pessoa e informe se ela pode votar (idade ≥ 16).
# idade = int(input("Qual é a idade: "))
# if idade >=16:
#     print("Pode votar!")
# else:
#     print("Não pode votar")

# # 4. Solicite um número e verifique se está entre 10 e 20.
# numero = int(input("Digite um número: "))
# if numero > 10 and numero <20:
#     print("Número entre 10 e 20")
# else: 
#     print("Número está fora")

# # 5. Pergunte a senha e verifique se está correta ("python123").
# senha = input("Digite a sua senha: ")
# if senha == "python123":
#     print("Senha correta")
# else:
#     print("Senha incorreta")

# # 6. Classifique uma nota (0-10) em "Ruim", "Bom" ou "Excelente".
# nota = float(input("Digite uma nota: "))
# if nota >=8:
#     print("Excelente")
# elif nota >=5:
#     print("Bom")
# else:
#     print("Ruim")

# # 7. Verifique se um ano é bissexto. 
# ano = int(input("Digite o ano: "))
# if (ano % 4 == 0 and ano % 100 !=0 ) or (ano % 400 == 0):
#     print("Ano bissexto.")
# else:
#     print("Não é ano bissexto.")

"""
1. (ano % 4 == 0 and ano % 100 != 0): O ano é divisível por 4 (resto 0), mas não é um ano secular (não termina em 00, ou seja, não é divisível por 100). Exemplos: 2024, 2028.
2. (ano % 400 == 0): Se o ano terminar em 00, ele só será bissexto se for divisível por 400. Exemplos: 2000 (é bissexto), 1900 e 2100 (não são bissextos).
"""


# # 8. Diga se três valores formam um triângulo e qual tipo (equilátero, isósceles ou escaleno).
# a = int(input("Lado A: "))
# b = int(input("Lado B: "))
# c = int(input("Lado C: "))

# if a < b + c and b < a + c and c < a + b:
#     if a == b == c:
#         print("Equilátero")
#     elif a == b or b == c or a == c:
#         print("Isósceles")
#     else:
#         print("Escaleno") 
# else:
#     print("Não é triângulo!")


# # 9. Crie um programa que leia dois números e mostre o maior.
# num1 = int(input("Primeiro número: "))
# num2 = int(input("Segundo número: "))
# print("Maior número é: ", num1 if num1 > num2 else num2)

# # 10. Implemente um sistema de cálculo de aumento de salário (10% se salário < 2000, senão 5%).
# salario = float(input("Digite o salário: "))
# if salario < 2000:
#     salario *= 1.10
# else: 
#     salario *= 1.05
# print(f"Novo salário: R${salario:.2f}")

# # 11. Verifique se uma letra é vogal ou consoante.
# letra = input("Digite: ".lower())
# if letra in "aeiou":
#     print("É vogal")
# else:
#     print("Consoante")

## 12. Determine o maior de três números.
# num1 = int(input("Digite o primeiro número: "))
# num2 = int(input("Digite o segundo número: "))
# num3 = int(input("Digite o terceiro número: "))

# print("Maior número: ", max(num1, num2, num3))


# # 13. Solicite um horário e informe "Bom dia", "Boa tarde" ou "Boa noite".
# hora = int(input("Digite a hora (0-23): "))
# if 0 <= hora < 12:
#     print("Bom dia!")
# elif 12 <= hora < 18:
#     print("Boa tarde!")
# else:
#     print("Boa noite!")

## 14. Calcule o IMC e informe a classificação (abaixo do peso, normal, sobrepeso, etc.).
# peso = float(input("Peso (Kg): "))
# altura = float(input("Digite a alutra: "))
# imc = peso / (altura ** 2)
# if imc < 18.5:
#     print("Abaixo")
# elif imc < 25:
#     print("Peso Normal")
# elif imc < 30:
#     print("Sobrepeso")
# else:
#     print("Obesidade")

# # 15. Peça um número e informe se é divisível por 3 e 5 ao mesmo tempo.
# num = int(input("Digite um número: "))
# if num % 3 == 0 and num % 5 == 0:
#     print("Divisível por 3 e 5.")
# else:
#     print("Não é Divisível por 3 e 5.")

# # 16. Verifique se um número é primo.
# num = int(input("Digite um número: "))
# print(f"resultado de 1/2: {num ** 0.5:.2f}")
# if num > 1:
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             print("Não é primo.")
#             break
#     else:
#         print("É primo.")
# else:
#     print("É primo.")    

# # 17. Crie um programa que calcule o preço de uma passagem com desconto baseado na idade (< 12 ou > 60).
# idade = int(input("Digite a idade: "))
# preco = float(input("Digite o preço: R$"))
# if idade < 12 or idade > 60:
#     preco *= 0.5
# print(f"Preço da passagem: R${preco:.2f}")

# # 18. Pergunte a distância de uma viagem e calcule o preço (R0, 50/𝑘𝑚𝑎𝑡é200𝑘𝑚; 𝑅0,45/km para distâncias maiores).
# distancia = float(input("Distância (km): "))
# preco = distancia * (0.45 if distancia > 200 else 0.5)
# print(f"Preço da viagem: R${preco:.2f}")

# # 19. Verifique se um número inteiro é quadrado perfeito.
# from math import sqrt

# num = int(input("Digite um número: "))
# if sqrt(num).is_integer():
#     print("É quadrado perfeito")
# else:
#     print("Não é quadrado perfeito")

# # 20. Desenvolva um programa que simule uma calculadora simples (adição, subtração, multiplicação, divisão).
# n1 = float(input("Primeiro número: "))
# n2 = float(input("Segundo número: "))
# operacao = input("Operação (+, -, *, /): ")

# if operacao == "+":
#     print(f"Resultado: {n1 + n2}")
# elif operacao == "-":
#     print(f"Resultado: {n1 - n2}")
# elif operacao == "*":
#     print(f"Resultado: {n1 * n2}")
# elif operacao == "/":
#     if n2 != 0:
#         print(f"Resultado: {n1/n2}")
#     else:
#         print("Erro: Divisão por zero!")
# else:
#     print("Operação inválida.")        

# match operacao:
#     case "+":
#         print(f"Resultado: {n1 + n2}")
#     case "-":
#         print(f"Resultado: {n1 - n2}")
#     case "*":
#         print(f"Resultado: {n1 * n2}")
#     case "/":
#         if n2!=0:
#             print(f"Resultado: {n1/n2}")
#         else:
#             print("Erro: Divisão por zero!")
#     case _:
#         print("Operação inválida.")



# # 4. Solicite um número e verifique se está entre 10 e 20.
while True:
    numero = int(input("Digite um número (ou 'sair' para encerrar): "))
    
    if numero > 10 and numero <20:
        print("Número entre 10 e 20")
    else: 
        print("Número está fora")
    sair = input("Digite sair para encerrar: ")
    if sair.lower() == "sair":
        break