# SISTEMA DE BIBLIOTECA 1.0

livros = []
leitores = []
emprestimos = []

def cadastrar_livro():
    print("\n===== CADASTRO DE LIVRO =====")
    titulo = input("Titulo: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Genero: ").strip()

    if titulo == "" or autor == "" or genero == "":
        print("Preencha todos os campos!")
        return

    while True:
        try:
            quantidade = int(input("Quantidade de exemplares: "))
            if quantidade > 0:
                break
            print("A quantidade deve ser maior que zero!")
        except ValueError:
            print("Digite um numero inteiro valido!")

    livro = {
        "id": len(livros) + 1,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "quantidade": quantidade,
        "disponiveis": quantidade
    }
    livros.append(livro)
    print("Livro cadastrado com sucesso!")


def cadastrar_leitor():
    print("\n===== CADASTRO DE LEITOR =====")
    nome = input("Nome do leitor: ").strip()

    if nome == "":
        print("O nome nao pode ficar vazio!")
        return

    leitor = {"id": len(leitores) + 1, "nome": nome}
    leitores.append(leitor)
    print(f"Leitor cadastrado! ID: {leitor['id']}")


def consultar_livros():
    print("\n===== ACERVO DA BIBLIOTECA =====")
    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        print("------------------------------")
        print(f"ID: {livro['id']}")
        print(f"Titulo: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Genero: {livro['genero']}")
        print(f"Disponiveis: {livro['disponiveis']}/{livro['quantidade']}")


def pesquisar_livro():
    print("\n===== PESQUISAR LIVRO =====")
    pesquisa = input("Digite o titulo ou autor: ").strip().lower()
    encontrou = False

    for livro in livros:
        if pesquisa in livro["titulo"].lower() or pesquisa in livro["autor"].lower():
            print("------------------------------")
            print(f"ID: {livro['id']}")
            print(f"Titulo: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")
            print(f"Disponiveis: {livro['disponiveis']}")
            encontrou = True

    if encontrou == False:
        print("Nenhum livro encontrado.")


def consultar_leitores():
    print("\n===== LEITORES CADASTRADOS =====")
    if len(leitores) == 0:
        print("Nenhum leitor cadastrado.")
        return

    for leitor in leitores:
        print("------------------------------")
        print(f"ID: {leitor['id']}")
        print(f"Nome: {leitor['nome']}")


def realizar_emprestimo():
    print("\n===== REALIZAR EMPRESTIMO =====")
    if len(livros) == 0 or len(leitores) == 0:
        print("Cadastre pelo menos um livro e um leitor primeiro!")
        return

    consultar_leitores()
    try:
        id_leitor = int(input("\nDigite o ID do leitor: "))
    except ValueError:
        print("ID invalido!")
        return

    leitor_encontrado = None
    for leitor in leitores:
        if leitor["id"] == id_leitor:
            leitor_encontrado = leitor
            break

    if leitor_encontrado is None:
        print("Leitor nao encontrado!")
        return

    consultar_livros()
    try:
        id_livro = int(input("\nDigite o ID do livro: "))
    except ValueError:
        print("ID invalido!")
        return

    livro_encontrado = None
    for livro in livros:
        if livro["id"] == id_livro:
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        print("Livro nao encontrado!")
        return

    if livro_encontrado["disponiveis"] <= 0:
        print("Este livro nao possui exemplares disponiveis!")
        return

    emprestimo = {
        "id": len(emprestimos) + 1,
        "leitor_id": leitor_encontrado["id"],
        "leitor": leitor_encontrado["nome"],
        "livro_id": livro_encontrado["id"],
        "livro": livro_encontrado["titulo"],
        "devolvido": False
    }
    emprestimos.append(emprestimo)
    livro_encontrado["disponiveis"] -= 1
    print("Emprestimo realizado com sucesso!")


def devolver_livro():
    print("\n===== DEVOLUCAO DE LIVRO =====")
    ativos = []

    for emprestimo in emprestimos:
        if emprestimo["devolvido"] == False:
            ativos.append(emprestimo)

    if len(ativos) == 0:
        print("Nao existem emprestimos ativos.")
        return

    for emprestimo in ativos:
        print("------------------------------")
        print(f"ID do emprestimo: {emprestimo['id']}")
        print(f"Leitor: {emprestimo['leitor']}")
        print(f"Livro: {emprestimo['livro']}")

    try:
        id_emprestimo = int(input("Digite o ID do emprestimo: "))
    except ValueError:
        print("ID invalido!")
        return

    encontrado = None
    for emprestimo in emprestimos:
        if emprestimo["id"] == id_emprestimo and emprestimo["devolvido"] == False:
            encontrado = emprestimo
            break

    if encontrado is None:
        print("Emprestimo nao encontrado ou ja devolvido!")
        return

    encontrado["devolvido"] = True
    for livro in livros:
        if livro["id"] == encontrado["livro_id"]:
            livro["disponiveis"] += 1
            break

    print("Livro devolvido com sucesso!")


def consultar_emprestimos():
    print("\n===== HISTORICO DE EMPRESTIMOS =====")
    if len(emprestimos) == 0:
        print("Nenhum emprestimo registrado.")
        return

    for emprestimo in emprestimos:
        print("------------------------------")
        print(f"ID: {emprestimo['id']}")
        print(f"Leitor: {emprestimo['leitor']}")
        print(f"Livro: {emprestimo['livro']}")
        if emprestimo["devolvido"]:
            print("Status: Devolvido")
        else:
            print("Status: Emprestado")


def gerar_relatorio():
    total_exemplares = 0
    total_disponiveis = 0
    emprestimos_ativos = 0

    for livro in livros:
        total_exemplares += livro["quantidade"]
        total_disponiveis += livro["disponiveis"]

    for emprestimo in emprestimos:
        if emprestimo["devolvido"] == False:
            emprestimos_ativos += 1

    total_emprestados = total_exemplares - total_disponiveis

    print("\n===== RELATORIO DA BIBLIOTECA =====")
    print(f"Titulos cadastrados: {len(livros)}")
    print(f"Leitores cadastrados: {len(leitores)}")
    print(f"Total de exemplares: {total_exemplares}")
    print(f"Livros disponiveis: {total_disponiveis}")
    print(f"Livros emprestados: {total_emprestados}")
    print(f"Emprestimos ativos: {emprestimos_ativos}")


while True:
    print("\n================================")
    print("      SISTEMA DE BIBLIOTECA")
    print("================================")
    print("[1] Cadastrar livro")
    print("[2] Cadastrar leitor")
    print("[3] Consultar acervo")
    print("[4] Pesquisar livro")
    print("[5] Consultar leitores")
    print("[6] Realizar emprestimo")
    print("[7] Devolver livro")
    print("[8] Historico de emprestimos")
    print("[9] Relatorio da biblioteca")
    print("[0] Sair")
    print("================================")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar_livro()
    elif opcao == "2":
        cadastrar_leitor()
    elif opcao == "3":
        consultar_livros()
    elif opcao == "4":
        pesquisar_livro()
    elif opcao == "5":
        consultar_leitores()
    elif opcao == "6":
        realizar_emprestimo()
    elif opcao == "7":
        devolver_livro()
    elif opcao == "8":
        consultar_emprestimos()
    elif opcao == "9":
        gerar_relatorio()
    elif opcao == "0":
        print("Encerrando o sistema. Obrigado!")
        break
    else:
        print("Opcao invalida! Tente novamente.")
