estoque= {}

while True:
    print("=======GERENCIADOR DE ESTOQUE=======")
    print("[1] ADICIONAR PRODUTO:")
    print("[2] REMOVER PRODUTO:")
    print("[3] VER ESTOQUE:")
    print("[4] ATUALIZAR QUANTIDADE:")
    print("[5] SAIR:")

    opcao=int(input("qual a opcao?"))

    if opcao==1:
        nome=input("qual o nome do  novo produto? ")
        quantidade=int(input("qual a quantidade?"))
        estoque[nome]=quantidade
        print("Produto adicionado com sucesso!!")

    elif opcao==2:
        nome=input("qual o nome do produto para remover do estoque? ")
        if nome in estoque:
            del estoque[nome]
            print("produto removido com sucesso!!")
    elif opcao==3:
        print("/n====ESTOQUE ATUAL===")
        for produto, estoque_atual in estoque.items():
            print(f"{produto}: {estoque_atual}")

    elif opcao==4:
        nome=input("qual o nome do produto? ")
        if nome in estoque:
            nova_quantidade=int(input("nova quantidade?"))
            estoque[nome]=nova_quantidade
            print("Quantidade atualizada!")

        else:
            print("produto nao encontrado")
    elif opcao==5:
        print("Opção inválida.")
        print("encerando sistema....")
        break
    else:
        print("Opção inválida.")

