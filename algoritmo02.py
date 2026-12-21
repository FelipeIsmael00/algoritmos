# Escreva em português o algoritmo para sacar dinheiro no caixa eletrônico, incluindo o caso de saldo insuficiente.

# Todo o processo inicia a partir da casa, o usuário deve pegar o seu cartão para que possa obter acesso ao caixa eletrônico. 
# Após isso ele irá pegar seu carro, ônibus ou forma de locomoção e ir até o seu banco onde seu dinheiro está depositado
# Chegando ao local do banco deverá se locomover até seu algum dos caixar, pegar seu cartão, inserir na máquina, realizar o processo de escolhas para realizar o saque.
# Possivelmente será: inserir seu cartão, colocar sua digital para liberar o seu acesso, após isso deverá escolher a opção de saque, inserir seu valor desejado.
# Se o usuário não possuir o valor desejado a máquina retorna que não pode ser sacado, pois não há o valor, caso tenha o valor as cédulas serão contadas pela máquina e podem ser retiradas do caixa
# Agora o algoritmo em python para a realização desse processo.

saldo = 500.0

cartao = input("Você trouxe seu cartão? (s/n) ").strip().lower() == "s"

if not cartao:
    print("Saque negado: é necessário ter o cartão.")
else:
    digital = input("Digital reconhecida? (s/n) ").strip().lower() == "s"

    if not digital:
        print("Saque negado: digital não reconhecida.")
    else:
        opcao = input("Escolha: 1 - Saque | 2 - Sair: ").strip()

        if opcao == "1":
            valor_desejado = float(input("Qual valor deseja sacar? "))

            if valor_desejado <= 0:
                print("Saque negado: valor inválido.")
            elif valor_desejado > saldo:
                print("Saque negado: saldo insuficiente.")
            else:
                saldo -= valor_desejado
                print("Saque realizado com sucesso! Retire suas cédulas.")
                print(f"Saldo atual: R$ {saldo:.2f}")
        else:
            print("Operação encerrada.")