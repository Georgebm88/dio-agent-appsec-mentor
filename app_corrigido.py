"""
Versão corrigida de app_vulneravel.py.

Correção: uso de consulta parametrizada (placeholders `?`), que faz
com que o driver do banco de dados trate a entrada do usuário sempre
como DADO, nunca como parte do comando SQL — eliminando a classe de
vulnerabilidade de SQL Injection nesse ponto do código.
"""

import sqlite3

def criar_banco_teste():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha_forte_123')")
    conn.commit()
    return conn


def login(conn, username: str, password: str) -> bool:
    """
    Versão corrigida: consulta parametrizada. A biblioteca sqlite3
    (e qualquer driver de banco de dados moderno) separa o comando SQL
    dos valores, de forma que o conteúdo de `username`/`password` nunca
    é interpretado como código SQL, independentemente do que contenha.
    """
    cursor = conn.cursor()
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    resultado = cursor.fetchone()
    return resultado is not None


if __name__ == "__main__":
    conn = criar_banco_teste()

    print("Login válido:", login(conn, "admin", "senha_forte_123"))
    print("Login inválido:", login(conn, "admin", "senha_errada"))

    # Mesmo uma tentativa de injection agora falha com segurança,
    # pois é tratada apenas como texto literal, não como SQL:
    tentativa_injection = "admin' --"
    print("Tentativa de injection (deve falhar):", login(conn, tentativa_injection, "qualquer"))
