usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if (usuario == "admin" or usuario == "user") and (senha == "1234"):
    print("Acesso permitido!")
else:
    print("Usuario/Senha inválidos! Acesso negado!")