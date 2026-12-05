placa = input("Digite a placa: ")

letras = "".join(c for c in placa if c.isalpha())
numeros = "".join(c for c in placa if c.isdigit())

print(f"Letras: {letras}")
print(f"Números: {numeros}")