# algoritmo que que leia dois números se a divisão foi inválida mostrar uma validação

numero1  = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

try:
    resultado = numero1 / numero2
    print("O resultado da divisão é:", resultado)
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")