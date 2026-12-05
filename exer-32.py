senha_valida = "0123456789"

senha = input("Digite a senha: ")

tam_senha = len(senha)

numDaSenha = "".join(c for c in senha if c.isdigit())

tam_numDaSen = len(numDaSenha)

if tam_senha >= 6 and tam_numDaSen >= 1:
    print(f"A senha é válida!")
    print(f"Senha digitada: {senha}.")
    print(f"A senha tem {tam_senha} caracteres.")
    print(f"A senha tem {tam_numDaSen} números.")
else:
    print("Senha inválida!")