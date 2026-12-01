# Desafio M01 · Calculadora de terminal
# Enunciado: aulas/M01_fundamentos/desafio/apostila.md no material do curso


def calcular(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            return "Erro: divisão por zero"
        return a / b
    else:
        return "Operação inválida"


a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
operacao = input("Escolha a operação (+, -, *, /): ")

resultado = calcular(a, b, operacao)
print(f"Resultado: {resultado}")
