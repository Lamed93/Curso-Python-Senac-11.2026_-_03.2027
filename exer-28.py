num = int(input("Digite um número: "))

if (num >= 1 and num <= 10) and (num != 5 and num != 7):
    print(f"'{num}' está entre 1 e 10, e não é 5 nem 7.")
else:
    print(f"'{num}' ou é 5 e 7, ou não está entre 1 e 10.")