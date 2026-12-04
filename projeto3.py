import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Informacoes do usuario

def pegar_valor():
    while True:
        try:
            valor = float(input("Qual foi o valor? R$ ").replace(",", "."))
            if valor <= 0:
                print("O valor precisa ser maior que zero!")
            else:
                return valor
        except ValueError:
            print("Digite um valor numerico valido!")


def pegar_tipo():
    while True:
        tipo = input("Qual foi o tipo de movimentacao? (lucro/gasto) ").lower().strip()
        if tipo == "lucro" or tipo == "gasto":
            return tipo
        print("Tipo invalido! Digite lucro ou gasto.")


def pegar_descricao():
    while True:
        descricao = input("Qual foi a descricao do lucro ou gasto? ").strip()
        if descricao != "":
            return descricao
        print("A descricao nao pode ficar vazia!")


def qual_origem():
    while True:
        origem = input("Qual foi a origem do lucro ou gasto? ").strip()
        if origem != "":
            return origem
        print("A origem nao pode ficar vazia!")


movimentacoes = []

# Funcoes principais

continuar = input("Deseja adicionar uma movimentacao? (S/N) ").upper().strip()

while continuar == "S":
    print("\\n--- Nova movimentacao ---")
    valor = pegar_valor()
    tipo = pegar_tipo()
    descricao = pegar_descricao()
    origem = qual_origem()

    movimentacao = {
        "valor": valor,
        "tipo": tipo,
        "descricao": descricao,
        "origem": origem
    }

    movimentacoes.append(movimentacao)
    print("\\nMovimentacao adicionada com sucesso!")

    while True:
        continuar = input("Deseja adicionar outra movimentacao? (S/N) ").upper().strip()
        if continuar == "S" or continuar == "N":
            break
        print("Digite apenas S ou N!")


def calcular_saldo(movimentacoes):
    saldo = 0.0
    for movimentacao in movimentacoes:
        if movimentacao["tipo"] == "lucro":
            saldo += movimentacao["valor"]
        elif movimentacao["tipo"] == "gasto":
            saldo -= movimentacao["valor"]
    return saldo


def calcular_lucros(movimentacoes):
    total_lucros = 0.0
    for movimentacao in movimentacoes:
        if movimentacao["tipo"] == "lucro":
            total_lucros += movimentacao["valor"]
    return total_lucros


def calcular_gastos(movimentacoes):
    total_gastos = 0.0
    for movimentacao in movimentacoes:
        if movimentacao["tipo"] == "gasto":
            total_gastos += movimentacao["valor"]
    return total_gastos


resultado_saldo = calcular_saldo(movimentacoes)
resultado_lucros = calcular_lucros(movimentacoes)
resultado_gastos = calcular_gastos(movimentacoes)

# Parte visual

if len(movimentacoes) > 0:
    mostrar_fluxo_de_caixa = input("\\nDeseja mostrar o fluxo de caixa? (S/N) ").upper().strip()

    if mostrar_fluxo_de_caixa == "S":
        print("\\n==============================")
        print("        FLUXO DE CAIXA")
        print("==============================")

        for movimentacao in movimentacoes:
            print(f"Descricao: {movimentacao['descricao']}")
            print(f"Origem: {movimentacao['origem']}")
            print(f"Tipo: {movimentacao['tipo']}")
            print(f"Valor: R$ {movimentacao['valor']:.2f}")
            print("------------------------------")

        print("\\nRESUMO FINANCEIRO")
        print("==============================")
        print(f"Total de lucros: R$ {resultado_lucros:.2f}")
        print(f"Total de gastos: R$ {resultado_gastos:.2f}")
        print(f"Saldo final: R$ {resultado_saldo:.2f}")

        if resultado_saldo > 0:
            print("Situacao: Saldo positivo!")
        elif resultado_saldo < 0:
            print("Situacao: Saldo negativo!")
        else:
            print("Situacao: Saldo zerado!")
else:
    print("\\nNenhuma movimentacao foi cadastrada.")

# Gerar planilha Excel

def gerar_planilha():
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Fluxo de Caixa"

    worksheet["A1"] = "Descricao"
    worksheet["B1"] = "Origem"
    worksheet["C1"] = "Tipo"
    worksheet["D1"] = "Valor"

    for movimentacao in movimentacoes:
        worksheet.append([
            movimentacao["descricao"],
            movimentacao["origem"],
            movimentacao["tipo"],
            movimentacao["valor"]
        ])

    # Formatacao do cabecalho
    for celula in worksheet[1]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = PatternFill(
            start_color="263238",
            end_color="263238",
            fill_type="solid"
        )
        celula.alignment = Alignment(horizontal="center")

    # Formatacao dos valores
    for linha in range(2, worksheet.max_row + 1):
        worksheet[f"D{linha}"].number_format = '"R$" #,##0.00'

    # Ajustar largura das colunas
    for coluna in worksheet.columns:
        maior_tamanho = 0
        letra_coluna = get_column_letter(coluna[0].column)
        for celula in coluna:
            if celula.value is not None:
                maior_tamanho = max(maior_tamanho, len(str(celula.value)))
        worksheet.column_dimensions[letra_coluna].width = maior_tamanho + 3

    worksheet.freeze_panes = "A2"

    # Aba de resumo financeiro
    resumo = workbook.create_sheet("Resumo Financeiro")
    resumo["A1"] = "RESUMO FINANCEIRO"
    resumo["A2"] = "Total de lucros"
    resumo["B2"] = resultado_lucros
    resumo["A3"] = "Total de gastos"
    resumo["B3"] = resultado_gastos
    resumo["A4"] = "Saldo final"
    resumo["B4"] = resultado_saldo

    resumo["A1"].font = Font(bold=True, color="FFFFFF")
    resumo["A1"].fill = PatternFill(
        start_color="263238",
        end_color="263238",
        fill_type="solid"
    )

    for linha in range(2, 5):
        resumo[f"A{linha}"].font = Font(bold=True)
        resumo[f"B{linha}"].number_format = '"R$" #,##0.00'

    resumo.column_dimensions["A"].width = 25
    resumo.column_dimensions["B"].width = 18

    workbook.save("fluxo_de_caixa.xlsx")
    print("\\nPlanilha gerada com sucesso!")
    print("Arquivo: fluxo_de_caixa.xlsx")


gerar_planilha()
