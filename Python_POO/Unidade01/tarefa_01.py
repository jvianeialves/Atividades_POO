estoque = {}  

while True:
    print("\n           PRODUTOS")
    print("1 -   CADASTRAR PRODUTO")
    print("2 -    EXCLUIR PRODUTO")
    print("3 -       ATUALIZAR ")
    print("4 -    EXIBIR PRODUTOS")
    print("5 -          SAIR")

    opcao = input("OPÇÃO: ")

    if opcao == "1":
        nome = input("DIGITE O NOME DO PRODUTO: ").title()
        qtd = int(input("DIGITE A QUANTIDADE: "))
        if nome in estoque:
            estoque[nome] += qtd
        else:
            estoque[nome] = qtd
        print(f"PRODUTO '{nome}' ADICIONADO COM SUCESSO.")

    elif opcao == "2":
        nome = input("PRODUTO A REMOVER: ").title()
        if nome in estoque:
            del estoque[nome]
            print(f"Produto '{nome}' REMOVIDO do estoque.")
        else:
            print(" PRODUTO NAO ENCONTRADO.")

    elif opcao == "3":
        nome = input("DIGITE O NOME DO PRODUTO: ").title()
        if nome in estoque:
            qtd = int(input("ENTRE COM A QUNTIDADE ATUAL: "))
            estoque[nome] = qtd
            print(f"ITEM '{nome}' ATUALIZADO PARA {qtd}UNIDADES EM ESTOQUE.")
        else:
            print("PRODUTO NAO ENCONTRADO.")

    elif opcao == "4":
        if estoque:
            print("\n PRODUTO NO ESTOQUE:")
            for produto, qtd in estoque.items():
                print(f"- {produto}: {qtd} unidades")
        else:
            print("ESTOQUE VAZIO!!!")

    elif opcao == "5":
        print("SAINDO DO SISTEMA... ")
        break

    else:
        print("Opção não é INVALIDA! Escolha numeros de 1 até 5!.")