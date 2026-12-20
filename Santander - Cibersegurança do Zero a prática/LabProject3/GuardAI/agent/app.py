import sqlite3

def fazer_login(usuario, senha):
    # Conectar ao banco de dados SQLite
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    
    if resultado:
        return "Acesso concedido"
    else:
        return "Acesso negado"