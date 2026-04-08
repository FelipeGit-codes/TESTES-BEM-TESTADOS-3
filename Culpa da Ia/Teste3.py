import os 

os.system("cls")

def inflacionar(preco):
    if preco >= 100:
        resultado = preco * 1.20
    else:
        resultado = preco * 1.10


print("= Solicitando dados =")
preco_produto = float(input("Digite o preço do produto:"))

preco_final = inflacionar(preco_produto)
print("= Exibindo dados =")
print(fr"Preço final: {preco_final}")






























