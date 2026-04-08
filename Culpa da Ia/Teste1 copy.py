import os 

# Função sem parâmetros e sem retorno.
def logo():
    os.system("cls")
    print("=======")
    print(" SENAI ")
    print("=======")


# Função COM parâmetros e COM retorno.
def somar(lista_numeros):
    soma = lista_numeros[0] + lista_numeros[0]
    return soma


# Função COM parâmetros e COM retorno.
def subtrair(lista_numeros):
    return lista_numeros[0] - lista_numeros[0]



# Função COM parâmetros e SEM retorno.
def multiplicar(lista_numeros):
    multiplicacao = lista_numeros[0] * lista_numeros[0]
    print(f"Multiplicação: {multiplicacao}")



# Função COM parâmetros e SEM retorno.
def dividir(lista_numeros):
    divisao = lista_numeros[0] / lista_numeros[0]
    print(f"Divisão: {divisao}")

        
lista_numeros = []
QUANTIDADE_NUMEROS = 2
logo()
print("= Solicitando dados =")
for i in range(QUANTIDADE_NUMEROS):
    numero = int(input(f"Digite o {i+1}º número: "))
    lista_numeros.append(numero)

soma = somar(lista_numeros)
subtração = subtrair(lista_numeros)


logo()
print("= Exibindo dados =")
print(f"Soma {soma}")
print(f"Subtrair {subtração}")
multiplicar(lista_numeros)
dividir(lista_numeros)
