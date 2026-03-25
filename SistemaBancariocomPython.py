menu = """

[1] Depositar
[2] Transferência
[3] Sacar
[4] Extrato
[0] Sair

=> """

import random

bancos = ["Nubank", "Caixa", "Banco do Brasil", "Inter"]
banco = random.choice(bancos)

saldo = 0
limite = 500
transf_diaria = 10000
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor do deposito: R$ "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "2":

        email = input("Digite o email do destinatário: ")
        def gerar_dados(email):
            nome_base = email.split("@")[0]
            nome = nome_base.capitalize()
            banco = random.choice(["Nubank", "Caixa", "Banco do Brasil", "Inter"])
            agencia = str(random.randint(1000, 9999))
            conta = str(random.randint(100000, 999999))
            return nome, banco, agencia, conta

        nome_completo, banco, agencia, conta = gerar_dados(email)
        print("\n===== DADOS DO DESTINATÁRIO =====")
        print(f"Nome: {nome_completo}")
        print(f"Banco: {banco}")
        print(f"Agência: {agencia}")
        print(f"Conta: {conta}")
        print("=================================")

        valor = float(input("Informe o valor da transferência: R$ "))

        excedeu_saldo = valor > saldo

        if excedeu_saldo:
            print("Falha na operação! Você não possui saldo suficiente.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Transferência: R$ {valor:.2f}\n"
            print("Transferência realizada com sucesso!")

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "3":
        valor = float(input("Informe o valor do saque: R$ "))

        excedeu_saldo = valor > saldo

        excedeu_transf_diaria = valor > transf_diaria

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("Falha na operação! Você não possui saldo suficiente.")

        elif excedeu_limite:
            print("Falha na operação! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Falha na operação! Máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("A operação falhou! O valor informado é inválido.")

    elif opcao == "4":
        print("\n============ EXTRATO ============")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("=================================")

    elif opcao == "0":
        break

    else:
        print("Resposta inválida, por favor selecione a opção correta.")

    def gerar_dados(email):
        nome_base = email.split("@")[0]
        nome = nome_base.capitalize()
