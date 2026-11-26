saldo = 1000

opcao = 0

while (opcao != 4):

    print("===== CAIXA ELETRÔNICO =====")
    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    opcao = int(input("Digite uma opção: "))

    if (opcao == 1) :
        print("Saldo atual: R$", saldo)

    elif (opcao == 2):
        valor = float(input("Digite o valor do depósito: R$ "))
        saldo = saldo + valor
        print("Depósito realizado com sucesso!")
        print("Saldo atual: R$", saldo)

    elif (opcao == 3):
        valor = float(input("Digite o valor do saque: R$ "))

        if valor <= saldo:
            saldo = saldo - valor
            print("Saque realizado com sucesso!")
            print("Saldo atual: R$", saldo)
        else:
            print("Valor do saque superior ao saldo disponível.")

    elif (opcao == 4):
        print("Programa encerrado. Obrigado por utilizar o caixa eletrônico!")

    else:
        print("Opção inválida.")