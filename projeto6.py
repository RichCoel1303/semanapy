# SISTEMA DE CALCULO DE IMC

def pegar_peso():
    while True:
        try:
            peso = float(input("Digite seu peso em kg: ").replace(",", "."))
            if peso > 0:
                return peso
            print("O peso precisa ser maior que zero!")
        except ValueError:
            print("Digite um valor numerico valido!")


def pegar_altura():
    while True:
        try:
            altura = float(input("Digite sua altura em metros (ex: 1.75): ").replace(",", "."))
            if altura > 0:
                return altura
            print("A altura precisa ser maior que zero!")
        except ValueError:
            print("Digite um valor numerico valido!")


def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc


def classificar_imc(imc):
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    elif imc < 35:
        classificacao = "Obesidade grau I"
    elif imc < 40:
        classificacao = "Obesidade grau II"
    else:
        classificacao = "Obesidade grau III"

    return classificacao


# Programa principal
print("==============================")
print("       CALCULADORA DE IMC")
print("==============================")

nome = input("Digite seu nome: ").strip()
if nome == "":
    nome = "Usuario"

peso = pegar_peso()
altura = pegar_altura()

resultado = calcular_imc(peso, altura)
classificacao = classificar_imc(resultado)

# Exibir resultado
print("\n==============================")
print("        RESULTADO DO IMC")
print("==============================")
print(f"Nome: {nome}")
print(f"Peso: {peso:.2f} kg")
print(f"Altura: {altura:.2f} m")
print(f"IMC: {resultado:.2f}")
print(f"Classificacao: {classificacao}")
print("==============================")
print("Calculo finalizado!")
print("==============================")

