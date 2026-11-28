"""
ATENÇÃO: código propositalmente vulnerável, criado apenas para fins
didáticos de laboratório, para ser analisado pelo DIO Agent com a
skill `vulnerability-analysis`. NUNCA use esse padrão em produção.

Vulnerabilidade: SQL Injection (OWASP A03:2021) na função de login,
causada pela concatenação direta da entrada do usuário na query SQL.
"""

import sqlite3

def criar_banco_teste():
    """Cria um banco de dados de teste em memória, apenas para o laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha_forte_123')")
    conn.commit()
    return conn


def login(conn, username: str, password: str) -> bool:
    """
    FUNÇÃO VULNERÁVEL: a entrada do usuário é concatenada diretamente
    na query SQL, permitindo SQL Injection (ex.: username = "admin' --").
    """
    cursor = conn.cursor()
    query = f"SELECT * FROM usuarios WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    return resultado is not None


if __name__ == "__main__":
    conn = criar_banco_teste()

    # Login legítimo
    print("Login válido:", login(conn, "admin", "senha_forte_123"))

    # Login com credenciais erradas (deveria falhar)
    print("Login inválido:", login(conn, "admin", "senha_errada"))
