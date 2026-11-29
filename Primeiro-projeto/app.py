import time
import banco
import funcoes

## Controle de registro simples.
# Menu inicial do sistema de registro de usuários.
clientes = []  # Lista para armazenar os clientes cadastrados.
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
        print("Cadastrar cliente.")
        codigo_cliente = input(
            "Digite o ID do cliente: "
        )  # Pede o ID do cliente, faz uma checagem, se o cliente exite o processo para se não..
        # o processo continua e o cliente é cadastrado.
        existente = False
        for cliente in clientes:
            if cliente["id"] == codigo_cliente:
                existente = True
                break

        if existente:
            print(f"Cliente com ID: {codigo_cliente} já está cadastrado.")
        else:
            nome_cliente = input("Digite o nome do cliente: ")
            clientes.append({"id": codigo_cliente, "nome": nome_cliente})

            print(
                f"Cliente cadastrado com sucesso! ID: {codigo_cliente}, Nome: {nome_cliente}"
            )

    elif opcao == "2":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        print("Listar cliente selecionado.")

        if not clientes:
            print("Nenhum cliente cadastrado.")
        else:
            for cliente in clientes:
                print(f"Código: {cliente['id']}, Nome: {cliente['nome']}")

    elif opcao == "3":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        # Aqui o código permite alterar o nome de um cliente existente, solicitando o ID do cliente e o novo nome.
        print("Alterar cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente que deseja alterar: ")

        cliente_encontrado = None
        for cliente in clientes:
            if cliente["id"] == codigo_cliente:
                cliente_encontrado = cliente
                break   

        if cliente_encontrado:
            novo_nome = input("Digite o novo nome do cliente: ")
            cliente_encontrado["nome"] = novo_nome
            nome_cliente = novo_nome  # Atualiza o nome do cliente para exibição na mensagem de sucesso.
            print(
                f"Cliente atualizado com sucesso! ID: {codigo_cliente}, Novo Nome: {nome_cliente}"
            )
        else:
            print(f"Cliente com ID {codigo_cliente} não encontrado.")

    elif opcao == "4":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        print("Remover cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente que deseja remover: ")
        
        removido = False
        for i, cliente in enumerate(clientes):
            if cliente["id"] == codigo_cliente:
                del clientes[i]
                print(f"Cliente com ID {codigo_cliente} removido com sucesso!")
                removido = True
                break

        if not removido:
            print(f"Cliente com ID {codigo_cliente} não encontrado.")

    elif opcao == "5":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        print("Buscar cliente selecionado.")
        codigo_cliente = input("Digite o ID do cliente ou o nome: ")

        cliente_encontrado = None
        for cliente in clientes:
            if cliente["id"] == codigo_cliente or cliente["nome"].lower() == codigo_cliente.lower():
                cliente_encontrado = cliente
                break
        
        if cliente_encontrado:
            print(f"Cliente encontrado! ID: {cliente_encontrado['id']} - Nome: {cliente_encontrado['nome']}")
        else:
            print(f"Cliente com ID {codigo_cliente} não encontrado.")

    elif opcao == "6":
        time.sleep(
            1
        )  # Simula um pequeno atraso para melhorar a experiência do usuário.
        print("Saindo do sistema.")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
