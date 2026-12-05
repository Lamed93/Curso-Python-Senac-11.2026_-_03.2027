letra = (input("Digite uma letra: "))

if "a" in letra:
    print(f"'{letra}' é a vogal, a.")
elif "e" in letra:
    print(f"'{letra}' é a vogal, e.")
elif "i" in letra:
    print(f"'{letra}' é a vogal, i.")
elif "o" in letra:
    print(f"'{letra}' é a vogal, o.")
elif "u" in letra:
    print(f"'{letra}' é a vogal, u.")
else:
    print(f"'{letra}' não é uma vogal.")