valor_compra = float(input("Digite o valor da compra: "))

desc10 = valor_compra * 0.9
desc20 = valor_compra * 0.8

if valor_compra <= 100:
    print(f"Valor total da compra: R${valor_compra:.2f}, sem desconto!")
    print(f"Valor final: R${valor_compra:.2f}.")
elif valor_compra > 100 and valor_compra <= 500:
    print(f"Valor total da compra: R${valor_compra:.2f}, 10% de desconto!")
    print(f"Valor final: R${desc10:.2f}.")
else:
    print(f"Valor total da compra: R${valor_compra:.2f}, 20% de desconto!")
    print(f"Valor final: R${desc20:.2f}.")