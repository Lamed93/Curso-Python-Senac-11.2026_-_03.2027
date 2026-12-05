cargos = ["admin", "editor", "visitante"]
acoes = ["ler", "editar", "excluir"]

cargo = input("Qual o seu cargo? ('admin', 'editor', 'visitante')")
acao = input("Qual a ação? ('ler', 'editar', 'excluir')")

if (cargo in cargos) and (acao in acoes):
    if cargo == "admin":
        print(f"Cargo escolhido: {cargo}.")
        print(f"Ação escolhida: {acao}.")
        print("Todas as ações permitidas!")
    elif (cargo == "editor") and (acao == "ler" or acao == "editar"):
        print(f"Cargo escolhido: {cargo}.")
        print(f"Ação escolhida: {acao}.")
        print(f"Permitido apenas ler e editar.")
    elif (cargo == "visitante") and (acao == "ler"):
        print(f"Cargo escolhido: {cargo}.")
        print(f"Ação escolhida: {acao}.")
        print(f"Permitido apenas ler.")
    else:
        print("Erro! cargo/ação inválidos/incompatíveis.")
else:
    print("Erro! cargo/ação inválidos/incompatíveis.")