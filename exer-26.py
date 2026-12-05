caractere = input("Digite um caractere: ")

letra = "abcdefghijklmnopqrstuvwxyz"
numero = "0123456789"

if caractere in letra:
    print(f"{caractere} é uma letra.")
elif caractere in numero:
    print(f"{caractere} é um número.")
else:
    print(f"{caractere} é um símbolo.")