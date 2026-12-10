# # 1. Verifique se um número é positivo, negativo ou zero.
# numero = int(input("Digite un número: "))
# if numero > 0:
#     print("positivo")
# elif numero < 0:
#     print("negativo")
# else:
#     print("Zero")

# # 2. Determine se um número é par ou ímpar.
# numero = int(input("Digite um número: "))
# if numero % 2 == 0:
#     print("par")
# else:
#     print("ímpar")

# # 3. Peça a idade de uma pessoa e informe se ela pode votar (idade ≥ 16).
# idade = int(input("Digite sua idade: "))
# if idade >= 16:
#     print("pode votar")
# else:
#     print("Não pode votar")

# # 4. Solicite um número e verifique se está entre 10 e 20.
# numero = int(input("Digite um número: "))
# if numero > 10 and numero < 20:
#     print("Número entre 10 e 20")
# else:
#     print("Número está fora")

# # 5. Pergunte a senha e verifique se está correta ("python123").
# senha = input("Digite a senha: ")
# if senha == 'python123':
#     print("Senha correta!")
# else:
#     print("Senha incorreta!")

# # 6. Classifique uma nota (0-10) em "Ruim", "Bom" ou "Excelente".
# nota = float(input("Digite uma nota: "))
# if nota >= 8:
#     print("Excelente")
# elif nota >= 5:
#     print("Bom")
# else:
#     print("Ruim")

# # 7. Verifique se um ano é bissexto. 
# ano = int(input("Digite um ano: "))
# if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
#     print("ano bissexto")
# else:
#     print("Ano não é bissexto")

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
#     elif a == b or b ==c or c == a:
#         print("Isósceles")
#     else:
#         ("Escaleno")
# else:
#     print("Não é triângulo")

# # 9. Crie um programa que leia dois números e mostre o maior.
# num1 = int(input("Digite um número: "))
# num2 = int(input("Digite outro número: "))
# print("Maior número é", num1 if num1 > num2 else num2)

# # 10. Implemente um sistema de cálculo de aumento de salário (10% se salário < 2000, senão 5%).
# salario = float(input("Digite o salário: "))
# if salario < 2000:
#     salario *= 1.10
# else:
#     salario *= 1.05
# print(f"Novo salário: R$ {salario:.2f}")

# # 11. Verifique se uma letra é vogal ou consoante.
# letra = input("Digite uma letra: ".lower())
# if letra in "aeiou":
#     print("Vogal")
# else:
#     print("Consoante")

## 12. Determine o maior de três números.
# num1 = int(input("Digite um número: "))
# num2 = int(input("Digite outro número: "))
# num3 = int(input("Digite mais um número: "))
# print("Maior numero: ",max(num1, num2, num3))


# # 13. Solicite um horário e informe "Bom dia", "Boa tarde" ou "Boa noite".


## 14. Calcule o IMC e informe a classificação (abaixo do peso, normal, sobrepeso, etc.).


# # 15. Peça um número e informe se é divisível por 3 e 5 ao mesmo tempo.


# # 16. Verifique se um número é primo.
   

# # 17. Crie um programa que calcule o preço de uma passagem com desconto baseado na idade (< 12 ou > 60).


# # 18. Pergunte a distância de uma viagem e calcule o preço (R0, 50/𝑘𝑚𝑎𝑡é200𝑘𝑚; 𝑅0,45/km para distâncias maiores).


# # 19. Verifique se um número inteiro é quadrado perfeito.


# # 20. Desenvolva um programa que simule uma calculadora simples (adição, subtração, multiplicação, divisão).


# if operacao == "+":
       





# # 4. Solicite um número e verifique se está entre 10 e 20.
