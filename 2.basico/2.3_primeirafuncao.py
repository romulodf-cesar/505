def somar(a, b):
    return a + b

def main():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    
    resultado = somar(num1, num2)
    
    print(f"A soma de {num1} e {num2} é {resultado}")
    
if __name__ == "__main__":
    main()
    
# Exercício: Modifique o código para que ele também possa subtrair, multiplicar e dividir dois números.