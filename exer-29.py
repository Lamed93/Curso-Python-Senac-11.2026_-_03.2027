placa = input("Digite a placa: ")

letras = "".join(c for c in placa if c.isalpha())
numeros = "".join(c for c in placa if c.isdigit())

print("Letras: ", letras)
print("Números: ", numeros)