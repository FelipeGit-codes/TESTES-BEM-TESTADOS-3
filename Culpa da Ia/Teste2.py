import os 

# Função sem parâmetros e sem retorno.
def logo():
    os.system("cls")
    print("=======")
    print(" SENAI ")
    print("=======")

# Função com parâmetros e com retorno.
def medir(a, b):
    return a *  100

logo()
print("= Solicitando dados =")
Metros = int(input("Digite o um número: "))


medição = medir(Metros, 100)

logo()
print("= Exibindo dados =")
print(f"Centimetros: {medição}")

