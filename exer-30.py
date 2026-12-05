# cargo = input("Qual o seu cargo? ('admin', 'editor', 'visitante')")
# acao = input("Qual a ação? ('ler', 'editar', 'excluir')")

# if cargo == "admin":
#     print("Admin: permitida todas as ações.")
# elif cargo == "editor":
#     print("Editor: apenas ler e editar.")
# elif cargo == "visitante":
#     print("Visitante: apenas ler.")

cargos = ["admin", "editor", "visitante"]
acoes = ["ler", "editar", "excluir"]

cargo = input("Digite o cargo: ")
acao = input("Digite a ação: ")

if (cargo in cargos) and (acao in acoes):
    print(f"Cargo: {cargo}")
    print(f"Ação: {acao}")
    for i in cargos:
        
    print(cargos.index())
    if cargo 