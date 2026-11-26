num = 0
positivos = 0
negativos = 0
zeros = 0

listaDeNumeros = []
 
for i in range(0,10):
    num = int(input("Digite um número inteiro:"))
    listaDeNumeros.append(num)

for i in listaDeNumeros:
    if(i == 0):
        zeros = zeros + 1
    elif(i > 0):
        positivos = positivos + 1
    elif(i < 0):
        negativos = negativos + 1

print(f"Quantidade de positivos: {positivos}")
print(f"Quantidade de negativos: {negativos}")
print(f"Quantidade de zeros: {zeros}")
