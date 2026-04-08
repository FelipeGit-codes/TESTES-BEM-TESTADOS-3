import os 

# Função sem parâmetros e sem retorno.
def logo():
    os.system("cls")
    print("=======")
    print(" SENAI ")
    print("=======")


# Função COM parâmetros e COM retorno.
def somar(a, b):
    return a + b 


# Função COM parâmetros e COM retorno.
def subtrair(a, b):
    return a - b



# Função COM parâmetros e SEM retorno.
def multiplicar(a, b):
    multiplicacao =  a * b
    print(f"Multiplicação: {multiplicacao}")



# Função COM parâmetros e SEM retorno.
def dividir(a, b):
    divisao =  a / b
    print(f"Divisão: {divisao}")

        
logo()
print("= Solicitando dados =")
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

soma = somar(n1, n2)
subtração = subtrair(n1, n2) 


logo()
print("= Exibindo dados =")
print(f"Soma {soma}")
print(f"Subtrair {subtração}")
multiplicar(n1, n2)
dividir(n1, n2)













