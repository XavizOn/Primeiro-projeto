import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

# Criar tabela de usuários
cursor.execute("""               
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL,
        nome TEXT NOT NULL        
      )
 """)

print("Banco de dados criado com sucesso!")
# Fechar a conexão com o banco de dados
conexao.close()
