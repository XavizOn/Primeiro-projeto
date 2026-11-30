import time
import banco
import funcoes

banco.criar_tabela()  # Chama a função para criar a tabela no banco de dados.

## Controle de registro simples.
# Menu inicial do sistema de registro de usuários.

while True:
    print("\nMenu Inicial")
    print("1. Cadastrar Cliente")
    print("2. Listar Clientes")
    print("3. Alterar Cliente")
    print("4. Remover Cliente")
    print("5. Buscar Cliente")
    print("6. Sair")

    # Solicita ao usuário que escolha uma opção do menu.
    opcao = input("Escolha uma opção: ")
    print("*" * 20)

    # Valida a opção escolhida e executa a ação correspondente.
    if opcao == "1":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("\nCadastrar cliente.")
        codigo_cliente = input("Digite o código do cliente: ")
        nome_cliente = input("Digite o nome do cliente: ")
        funcoes.cadastrar_cliente(
            codigo_cliente, nome_cliente
        )  # Chama a função para cadastrar o cliente no banco de dados.

    elif opcao == "2":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("\nListar cliente selecionado.")
        funcoes.listar_clientes()  # Chama a função para listar os clientes cadastrados no banco de dados.

    elif opcao == "3":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("\nAlterar cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente que deseja alterar: ")
        novo_nome = input("Digite o novo nome do cliente: ")
        funcoes.alterar_cliente(
            codigo_cliente, novo_nome
        )  # Chama a função para alterar o nome do cliente no banco de dados.

    elif opcao == "4":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("\nRemover cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente que deseja remover: ")
        funcoes.excluir_cliente(
            codigo_cliente
        )  # Chama a função para remover o cliente do banco de dados.

    elif opcao == "5":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("\nBuscar cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente ou o nome: ")
        funcoes.buscar_cliente(codigo_cliente)  # Chama a função para buscar o cliente no banco de dados.

    elif opcao == "6":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        
        print("Saindo do sistema.")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
