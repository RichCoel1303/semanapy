import random

print("==============================")
print("       RPG - A JORNADA")
print("==============================")

# PERSONAGEM
nome = input("Digite o nome do heroi: ")

vida = 100
vida_maxima = 100
ataque = 15
xp = 0
nivel = 1
pocoes = 3

monstros = [
    {"nome": "Goblin", "vida": 40, "ataque": 8, "xp": 20},
    {"nome": "Lobo Selvagem", "vida": 50, "ataque": 12, "xp": 30},
    {"nome": "Orc", "vida": 70, "ataque": 15, "xp": 40}
]

print(f"\nBem-vindo, {nome}!")
print("Sua aventura comeca!")

# JOGO
while vida > 0:
    monstro = random.choice(monstros)
    vida_monstro = monstro["vida"]

    print("\n==============================")
    print(f"Um {monstro['nome']} apareceu!")
    print("==============================")

    # BATALHA
    fugiu = False
    while vida_monstro > 0 and vida > 0:
        print(f"\n{nome} - Vida: {vida}/{vida_maxima}")
        print(f"{monstro['nome']} - Vida: {vida_monstro}")
        print("\n[1] Atacar")
        print("[2] Usar pocao")
        print("[3] Fugir")

        escolha = input("Escolha: ")

        if escolha == "1":
            dano = random.randint(max(1, ataque - 5), ataque + 5)
            vida_monstro -= dano
            print(f"\nVoce causou {dano} de dano!")

            if vida_monstro > 0:
                dano_monstro = random.randint(
                    max(1, monstro["ataque"] - 3),
                    monstro["ataque"] + 3
                )
                vida -= dano_monstro
                print(f"O monstro causou {dano_monstro} de dano!")

        elif escolha == "2":
            if pocoes > 0:
                cura = 30
                vida += cura
                if vida > vida_maxima:
                    vida = vida_maxima
                pocoes -= 1
                print(f"Voce recuperou {cura} de vida!")
                print(f"Pocoes restantes: {pocoes}")
            else:
                print("Voce nao possui pocoes!")

        elif escolha == "3":
            print("Voce fugiu da batalha!")
            fugiu = True
            break

        else:
            print("Opcao invalida!")

    # VITORIA
    if vida_monstro <= 0:
        print(f"\nVoce derrotou o {monstro['nome']}!")
        xp += monstro["xp"]
        print(f"XP recebido: {monstro['xp']}")

        if xp >= nivel * 50:
            xp -= nivel * 50
            nivel += 1
            ataque += 5
            vida_maxima += 20
            vida = vida_maxima

            print("\n*** SUBIU DE NIVEL! ***")
            print(f"Nivel atual: {nivel}")
            print(f"Ataque aumentado para: {ataque}")
            print(f"Vida maxima: {vida_maxima}")

    if vida <= 0:
        print("\nVoce foi derrotado!")
        print("FIM DE JOGO!")
        break

    continuar = input("\nContinuar aventura? (S/N): ").upper()
    if continuar == "N":
        print("\nVoce encerrou sua aventura.")
        break

print("\nObrigado por jogar!")
