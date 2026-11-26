num = int(input("Digite um número inteiro positivo:"))

resultado = 0

for i in range(1,num+1):
    print(f"Tabuada do {i}:")
    for j in range(1,10+1):
        print(f"{i} x {j} = {i * j}")