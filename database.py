import sqlite3

def conectar():
    conn = sqlite3.connect("sistema_de_investimento.db")
    return conn


def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS acoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT NOT NULL,
            preco REAL NOT NULL,
            data TEXT NOT NULL                                
        )
                   """)
    

def inserir_acao(ticker, preco, data):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO acoes (ticker,preco,data)
        VALUES (?,?,?)
                   """,(ticker,preco,data))
    
    conn.commit()
    conn.close()

if __name__== "__main__":
    criar_tabela()
    print("Banco e tabela criados")