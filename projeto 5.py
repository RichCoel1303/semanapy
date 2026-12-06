# ==========================================
#          JOGO DA VELHA EM PYTHON
# ==========================================

# Tabuleiro do jogo
tabuleiro = [" " for espaco in range(9)]

# Mostrar o tabuleiro

def mostrar_tabuleiro():
    print()
    print(f" {tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]} ")
    print("---+---+---")
    print(f" {tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]} ")
    print("---+---+---")
    print(f" {tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]} ")
    print()


# Verificar se alguem venceu

def verificar_vitoria(jogador):
    combinacoes = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combinacao in combinacoes:
        if (tabuleiro[combinacao[0]] == jogador and
            tabuleiro[combinacao[1]] == jogador and
            tabuleiro[combinacao[2]] == jogador):
            return True

    return False


# Verificar empate

def verificar_empate():
    for espaco in tabuleiro:
        if espaco == " ":
            return False

    return True


# Jogo principal

print("==============================")
print("       JOGO DA VELHA")
print("==============================")

jogador1 = input("Nome do jogador 1 (X): ")
jogador2 = input("Nome do jogador 2 (O): ")

if jogador1.strip() == "":
    jogador1 = "Jogador 1"

if jogador2.strip() == "":
    jogador2 = "Jogador 2"

jogador_atual = "X"
partida_ativa = True

while partida_ativa:

    mostrar_tabuleiro()

    if jogador_atual == "X":
        nome_atual = jogador1
    else:
        nome_atual = jogador2

    print(f"Vez de {nome_atual} ({jogador_atual})")

    # Solicitar jogada
    while True:
        try:
            jogada = int(input("Escolha uma posicao (1 a 9): "))

            if jogada < 1 or jogada > 9:
                print("Escolha um numero entre 1 e 9!")
            elif tabuleiro[jogada - 1] != " ":
                print("Essa posicao ja esta ocupada!")
            else:
                break

        except ValueError:
            print("Digite um numero valido!")

    # Registrar jogada
    tabuleiro[jogada - 1] = jogador_atual

    # Verificar resultado
    if verificar_vitoria(jogador_atual):
        mostrar_tabuleiro()
        print("==============================")
        print(f"PARABENS, {nome_atual}!")
        print(f"O jogador {jogador_atual} venceu!")
        print("==============================")
        partida_ativa = False

    elif verificar_empate():
        mostrar_tabuleiro()
        print("==============================")
        print("EMPATE! Ninguem venceu.")
        print("==============================")
        partida_ativa = False

    else:
        # Alternar jogador
        if jogador_atual == "X":
            jogador_atual = "O"
        else:
            jogador_atual = "X"

print("\nFim de jogo! Obrigado por jogar.")
