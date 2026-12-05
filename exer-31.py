cursos = ["tecnologia", "arte", "esportes"]
niveis = ["iniciante", "avançado"]

cursoDeInteresse = input("Qual o curso de interesse? ('tecnologia', 'arte' ou 'esportes')")
nivel = input("Nível de interesse: ('iniciante', 'avançado')")

if (cursoDeInteresse in cursos) and (nivel in niveis) and (cursoDeInteresse == "tecnologia" or cursoDeInteresse == "arte") and (nivel == "iniciante"):
    print(f"Curso escolhido: {cursoDeInteresse}")
    print(f"Nível escolhido: {nivel}")
    print("Curso básico!")
elif (cursoDeInteresse in cursos) and (nivel in niveis) and (cursoDeInteresse == "tecnologia" or cursoDeInteresse == "arte") and (nivel == "avançado"):
    print(f"Curso escolhido: {cursoDeInteresse}")
    print(f"Nível escolhido: {nivel}")
    print("Curso avançado!")
else:
    print("Curso geral!")