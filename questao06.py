senha = int(input("Digite uma senha numérica:"))

validacao = 0

while (validacao != senha):
    validacao = int(input("Digite a senha:"))

if (validacao == senha ):
    print("Acesso autorizado!")

