import sqlite3


# Função para cadastrar um cliente no banco de dados
def cadastrar_cliente(codigo, nome):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "INSERT INTO clients (codigo, nome) VALUES (?, ?)", (codigo, nome)
        )
        conexao.commit()
        print(f"Cliente {codigo} - {nome} cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print(f"Erro ao cadastrar cliente: Código {codigo} já existe.")
    finally:
        conexao.close()


# Função para listar todos os clientes do banco de dados
def listar_clientes():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT codigo, nome FROM clients")
    clientes = cursor.fetchall()
    conexao.close()

    if not clientes:
        print("Nenhum cliente encotrado.")
    else:
        print("\nListar clientes:")
        for cliente in clientes:
            print(f"Código: {cliente[0]}, Nome: {cliente[1]}")


# Função para buscar um cliente pelo código
def alterar_cliente(codigo, novo_nome):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute("UPDATE clients SET nome = ? WHERE codigo = ?", (novo_nome, codigo))
    conexao.commit()

    if cursor.rowcount > 0:
        print(f"Cliente {codigo} atualizado para {novo_nome} com sucesso!")
    else:
        print(f"Erro: Cliente com o código {codigo} não encontrado.")

# Função para excluir um cliente pelo código
def excluir_cliente(codigo):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM clients WHERE codigo = ?", (codigo,))
    conexao.commit()

    if cursor.rowcount > 0:
        print(f"Cliente {codigo} excluído com sucesso!")
    else:
        print(f"Erro: Cliente com o código {codigo} não encontrado.")
    conexao.close()


# Buscando cliente cadastrado pelo Nome
def buscar_cliente(termo):
     conexao = sqlite3.connect("banco.db")
     cursor = conexao.cursor()
     cursor.execute("SELECT codigo, nome FROM clients WHERE codigo = ? OR nome LIKE ?", (termo, f"%{termo}%"))
     clientes = cursor.fetchall()
     conexao.close()

     if clientes:
         print("\nClientes encontrados:")
         for cliente in clientes:
                print(f"Código: {cliente[0]}, Nome: {cliente[1]}")
     else:
         print("Error: Nenhum cliente encontrado com o termo fornecido.")
                    
     