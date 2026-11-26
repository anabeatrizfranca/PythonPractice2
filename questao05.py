quantidade = int(input("Digite um número:"))

soma = 0
media = 0
maior = 0
menor = 0

for i in range(quantidade):
    
    numero = int(input(f"Diga o número {i+1}:"))

    soma += numero

    if (i == 0):
       maior = numero
       menor = numero

    else:
        if(numero > maior):
          maior = numero

        if(numero < menor):
          menor = numero

    media = soma / quantidade
          
       
print(f"A soma é: {soma}")
print(f"A média é: {media}")
print(f"O maior é: {maior}")
print(f"O menor é: {menor}")