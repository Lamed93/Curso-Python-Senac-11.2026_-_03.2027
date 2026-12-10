'''
Desafio 1 – Controle de Estoque Simplificado​
Peça ao usuário a quantidade inicial de produtos em estoque.​
Use while para permitir registrar vendas e reposições até o usuário digitar “sair”.​
Ao final, exiba o saldo de produtos.​
'''

print("\n----Exercício Produtos em estoque---------")
qtd_produto =  int(input("Digite a quantidade de produto inicial: "))
estoque_inicial = qtd_produto

while True:
    vendas = input("Digite a quantidade vendida: ")
    if vendas == "sair":
        break
    qtd_produto -= int(vendas)     
    reposicao =  estoque_inicial - qtd_produto
    print(f"O subtotal de vendas é {qtd_produto}. Foram vendidos {vendas} e precisar repor {reposicao} produtos no estoque.")
    if qtd_produto == 0 :
        print("Estoque zerado! Venda interropida!")
        break
print(f"O saldo total de produtos é: {qtd_produto}.")

'''
Desafio 2 – Cálculo de Média de Temperaturas Semanais​
Peça as temperaturas de 7 dias usando for.​
Calcule e exiba:​

a média da semana​
a maior temperatura​
a menor temperatura​
'''

print("\n----Exercício Temperatura---------")
soma_temperatura = 0.0
maior_temperatura = float('-inf')
menor_temperatura = float('inf')

for dia in range(1,8):
    temp = float(input(f"Digite a temperatura do {dia}° dia (C°): "))
    soma_temperatura += temp

    if temp > maior_temperatura:
        maior_temperatura = temp

    if temp < menor_temperatura:
        menor_temperatura = temp

media_semanal = soma_temperatura / 7
print("\n---Resumo da Senana---")
print(f"Média da semana: {media_semanal}°C")
print(f"Maior temperatura: {maior_temperatura}°C")
print(f"Menor temperatura: {menor_temperatura}°C")




'''
Desafio 3 – Simulador de Caixa Eletrônico​
Peça um valor de saque.​
Use while para calcular quantas cédulas de 100, 50, 20 e 10 reais são necessárias.​
Exiba o detalhamento do saque.​
(Exemplo: “2 notas de 100, 1 nota de 50, 1 nota de 20…")​

'''

print("\n----Exercício Caixa Eletrônico---------")
valor = int(input("Digite o valor do saque (múltiplo de 10): R$"))
if valor <=0 or valor % 10 != 0:
    print("Valor inválido. Este Caixa possui apenas notas de R$ 100, R$ 50, R$ 20 e R$ 10")
else:
    celulas_100 = 0
    celulas_50 = 0
    celulas_20 = 0
    celulas_10 = 0

    restante = valor

    while restante > 0:
        if restante >= 100:
            restante -= 100
            celulas_100 += 1
        elif restante >= 50:
            restante -= 50
            celulas_50 += 1
        elif restante >=20:
            restante -= 20
            celulas_20 += 1
        elif restante >=10:
            restante -= 10
            celulas_10 +=1

    detalhes = []
    if celulas_100 > 0:
        detalhes.append(f"{celulas_100} nota(s) de 100")
    if celulas_50 > 0:
        detalhes.append(f"{celulas_50} nota(s) de 50")
    if celulas_20 > 0:
        detalhes.append(f"{celulas_20} nota(s) de 20")
    if celulas_10 > 0:
        detalhes.append(f"{celulas_10} nota(s) de 10")

    print(f"\nSaque de R$ {valor} realizado")