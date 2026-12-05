nm_produto = input("Digite o nome do produto: ")
quantidade = int(input("Digite a quantidade de produto: "))
preco_produto = float(input("Digite o preço do produto: "))

val_tot_compra = preco_produto * quantidade

print(f"Produto: {nm_produto}.")
print(f"Quantidade pedida: {quantidade}.")
print(f"Preço da unidade: R${preco_produto:.2f}.")
print(f"Valor total da compra: R${val_tot_compra:.2f}.")