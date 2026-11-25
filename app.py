## Controle de registro simples.
# Menu inicial do sistema de registro de usuários.
while True: 
    print('\nMenu inicial')
    print('1 - Cadatrar Cliente')
    print('2 - Listar Clientes')
    print('3 - Alterar Cliente')
    print('4 - Remover Cliente')
    print('5 - Sair')

    opcao = input('Digite a opção desejada: ')

    if opcao == "1":
        print('Opcao de Cadastro de Cliente selecionada')
        codigo = input('Digite o código do cliente: ')
        nome = input('Digite o nome do cliente: ')

        print(f'Clinte cadastrado com sucesso! Código: {codigo}, Nome: {nome}')
        
    elif opcao == "2":
        print('Opcao de Listar Clientes selecionada')
        
    elif opcao == "3":
        print('Opcao de Alterar Cliente selecionada')
        codigo = input('Digite o código do cliente que deseja alterar: ')
        novo_nome = input('Digite o novo nome do cliente: ')
        
        print(f'Cliente com código {codigo} alterado com sucesso para o nome: {novo_nome}')
        
    elif opcao == "4":
        print('Opcao de Remover Cliente selecionada')
        codigo = input('Digite o código do cliente que deseja remover: ')
        
        print(f'Cliente com código {codigo} removido com sucesso!')
        
    elif opcao == "5":
        print('Opcao de Sair selecionada')
        break
    else:
        print('Opção escolhida não existe, por favor "selecione uma opção válida.')


    