import random

print("==============================")
print("       BATALHA NAVAL")
print("==============================")

tabuleiro = []

for linha in range(5):
    tabuleiro.append(["~"] * 5)

navio_linha = random.randint(0, 4)
navio_coluna = random.randint(0, 4)

tentativas = 5
acertou = False

print("\nEncontre o navio escondido!")
print("O tabuleiro possui 5 linhas e 5 colunas.")
print("Voce tem 5 tentativas. Boa sorte!")

while tentativas > 0 and acertou == False:

    print("\n   0 1 2 3 4")
    for i in range(5):
        print(i, " ".join(tabuleiro[i]))

    print("\nTentativas restantes:", tentativas)

    try:
        linha = int(input("Escolha uma linha (0 a 4): "))
        coluna = int(input("Escolha uma coluna (0 a 4): "))
    except ValueError:
        print("Digite apenas numeros!")
        continue

    if linha < 0 or linha > 4 or coluna < 0 or coluna > 4:
        print("Posicao invalida! Escolha valores entre 0 e 4.")
        continue

    if tabuleiro[linha][coluna] == "X" or tabuleiro[linha][coluna] == "O":
        print("Voce ja tentou essa posicao!")
        continue

    if linha == navio_linha and coluna == navio_coluna:
        tabuleiro[linha][coluna] = "X"
        acertou = True
        print("\nBOOM! Voce encontrou o navio!")
    else:
        tabuleiro[linha][coluna] = "O"
        tentativas -= 1
        print("Agua! Voce errou o disparo.")

print("\n   0 1 2 3 4")
for i in range(5):
    print(i, " ".join(tabuleiro[i]))

if acertou == True:
    print("\nParabens! Voce venceu a batalha!")
else:
    print("\nSuas tentativas acabaram!")
    print("O navio estava na linha", navio_linha, "e coluna", navio_coluna)

print("\nFim de jogo!")
