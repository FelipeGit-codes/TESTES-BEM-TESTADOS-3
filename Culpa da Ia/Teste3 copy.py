import os 

os.system("cls")

def inflacionarv1(preco):
    if preco >= 100:
        resultado = preco * 1.20
    else:
        resultado = preco * 1.10
    return resultado


def inflacionarv2(preco):
    if preco >= 100:
        return preco * 1.20
    else:
        return preco * 1.10


def inflacionarv3(preco):
    return preco * 1.20 if preco >= 100 else preco * 1.10


print("= Solicitando dados =")
preco_produto = float(input("Digite o preço do produto:"))

preco_final_v1 = inflacionarv1(preco_produto)
preco_final_v2 = inflacionarv2(preco_produto)
preco_final_v3 = inflacionarv3(preco_produto)

print("\n= Exibindo dados =")
print(fr"Preço final - v1: {preco_final_v1}")
print(fr"Preço final - v2: {preco_final_v2}")
print(fr"Preço final - v3: {preco_final_v3}")






























