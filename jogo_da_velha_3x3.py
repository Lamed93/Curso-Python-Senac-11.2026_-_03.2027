# Cria três linhas independentes, cada uma com três espaços que representam casas vazias.
tabuleiro = [[" "]*3 for _ in range(3)]

# Recebe a linha e a coluna da jogada (índices de 0 a 2) e o símbolo do jogador.
def jogar(linha, coluna, simbolo):
    # Verifica se a casa escolhida está vazia.
    if tabuleiro[linha][coluna] == " ":
        # Grava o símbolo na casa escolhida.
        tabuleiro[linha][coluna] = simbolo
        # Informa a quem chamou a função que a jogada foi registrada.
        return True
    # Se a casa estiver ocupada, indica que a jogada foi recusada.
    return False

# Verifica se o símbolo s preenche alguma linha, coluna ou diagonal.
def venceu(simbolo):
    # Usa i para percorrer os três índices do tabuleiro.
    for indice in range(3):
        # Fixa a linha i e percorre as colunas com j. all exige que as três casas tenham s.
        if all(tabuleiro[indice][indice_coluna] == simbolo for indice_coluna in range(3)): return True
        # Fixa a coluna i e percorre as linhas com j. Retorna True se todas tiverem s.
        if all(tabuleiro[indice_linha][indice] == simbolo for indice_linha in range(3)): return True
    # Na diagonal principal, os índices de linha e coluna são iguais.
    if all(tabuleiro[indice][indice] == simbolo for indice in range(3)):
        return True
    # Na outra diagonal, a coluna diminui à medida que a linha aumenta.
    return all(tabuleiro[indice][2 - indice] == simbolo for indice in range(3))


# Exibe o tabuleiro com linhas e colunas numeradas de 1 a 3.
def mostrar_tabuleiro():
    print("\n    1   2   3")
    for indice_linha in range(len(tabuleiro)):
        linha = tabuleiro[indice_linha]
        print(f"{indice_linha + 1} | " + " | ".join(linha) + " |")


# Conduz uma partida local entre duas pessoas.
def partida():
    simbolo_atual = "X"
    total_jogadas_validas = 0

    # Repete até alguém vencer ou até as nove casas ficarem ocupadas.
    while total_jogadas_validas < 9:
        mostrar_tabuleiro()
        try:
            # input devolve texto, e int converte cada resposta para um número inteiro.
            linha = int(input(f"Jogador {simbolo_atual}, escolha a linha (1 a 3): "))
            coluna = int(input("Escolha a coluna (1 a 3): "))
        except ValueError:
            # Volta ao início do turno se a conversão falhar.
            print("Digite um número inteiro de 1 a 3.")
            continue
        except (EOFError, KeyboardInterrupt):
            # Encerra a partida se a entrada fechar ou se alguém pressionar Ctrl+C.
            print("\nPartida encerrada.")
            return

        # Valida os números antes de usá-los para acessar o tabuleiro.
        if not (1 <= linha <= 3 and 1 <= coluna <= 3):
            print("Linha e coluna devem estar entre 1 e 3.")
            continue
        # Subtrai 1 porque os índices das listas começam em zero.
        if not jogar(linha - 1, coluna - 1, simbolo_atual):
            print("Essa casa já está ocupada. Tente outra.")
            continue

        # Conta apenas jogadas aceitas e verifica a vitória antes de trocar de jogador.
        total_jogadas_validas += 1
        if venceu(simbolo_atual):
            mostrar_tabuleiro()
            print(f"Jogador {simbolo_atual} venceu!")
            return
        # Alterna entre X e O para o próximo turno.
        simbolo_atual = "O" if simbolo_atual == "X" else "X"

    # Se as nove casas foram preenchidas sem vitória, mostra o empate.
    mostrar_tabuleiro()
    print("Empate!")

''''
__name__ é uma variável especial que o Python preenche automaticamente.
Ao executar "python3 jogo_da_velha_3x3.py", seu valor é a string "__main__".
O operador == compara os dois valores. Se forem iguais, partida() inicia o jogo.
Ao usar "import jogo_da_velha_3x3", __name__ vale "jogo_da_velha_3x3".
Nesse caso, a comparação dá False e as funções ficam disponíveis sem iniciar a partida.
'''

if __name__ == "__main__":
    partida()
