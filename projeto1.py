#Sistema veterinario
print("==== SISTEMA VETERINARIO 1.0 ====")
print("Seja bem vindo, vamos começar o cadastro, primeiro:")

pacientes = []

cadastro = True
while cadastro == True:
    #CADASTRO
    print("Qual a especie de animal?")
    print("[1] Cachorro")
    print("[2] Gato")
    print("[3] Passaro")
    print("[4] Peixe")
    animal = input("Opção: ")

    if animal == "1":
        animal = "Cachorro"
    elif animal == "2":
        animal = "Gato"
    elif animal == "3":
        animal = "Passaro"
    elif animal == "4":
        animal = "Peixe"
    else:
        print("Animal não identificado")
        continue

    print(f"Certo temos um {animal} para ser atendido!")
    nome = input("Qual o nome do seu pet: ")
    print("Agora que sabemos o nome..")
    idade = int(input("Qual da idade do seu pet: "))

    confirmacao = input(f"Então o seu pet se chama {nome} e tem {idade} anos de idade correto? S/N ").upper()
    if confirmacao == "S":
        print("Qual o tipo de atendimento?")
        print("[1] Consulta")
        print("[2] Emergencia")
        print("[3] Cirurgia")
        print("[4] Medicação")
        tipoatnd = int(input("Opção: "))
        if tipoatnd == 1:
            atendimento = "Consulta"
        elif tipoatnd == 2:
            atendimento = "Emergência"
        elif tipoatnd == 3:
            atendimento = "Cirurgia"
        elif tipoatnd == 4:
            atendimento = "Medicação"
        else:
            print("opção invalida")
            continue

        animal_cadastrado = {
            "nome": nome,
            "idade": idade,
            "especie": animal,
            "atendimento": atendimento
        }

        pacientes.append(animal_cadastrado)

        #FICHA
        print("=====================")
        print(f"Nome: {nome}")
        print(f"Idade: {idade}")
        print(f"Especie: {animal}")
        print(f"Tipo de atendimento: {atendimento}")
        print("=====================")

        continuar = input("Deseja cadastrar outro animal? S/N ").upper()

        if continuar == "N":
            cadastro = False
        elif continuar == "S":
            print("Iniciando novo cadastro...")
        else:
            print("Opção inválida")
            continue


    elif confirmacao == "N":
        print("Reiniciando cadastro")
        continue
    else:
        print("Resposta invalida")
        continue

for paciente in pacientes:
    print("//=============//=============//")
    print(f"Nome: {paciente['nome']}")
    print(f"Idade: {paciente['idade']}")
    print(f"Espécie: {paciente['especie']}")
    print(f"Atendimento: {paciente['atendimento']}")
    print("//=============//=============//")