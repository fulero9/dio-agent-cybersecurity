import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("admin", "senha-super-secreta"),
    )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cursor = conn.cursor()
    # VERSÃO CORRIGIDA: consulta parametrizada evita SQL Injection
    query = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    print("Login válido:", login(conn, "admin", "senha-super-secreta"))
    print("Login inválido:", login(conn, "admin", "errada"))
    print("Teste SQLi:", login(conn, "admin' --", "qualquer-coisa"))
