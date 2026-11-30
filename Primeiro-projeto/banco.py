import sqlite3


def criar_tabela():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    # Criar tabela de usuários

    cursor.execute("""               
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nome TEXT NOT NULL        
          )
     """)
    conexao.commit()

    print("Banco de dados criado com sucesso!")
    # Fechar a conexão com o banco de dados
    conexao.close()
