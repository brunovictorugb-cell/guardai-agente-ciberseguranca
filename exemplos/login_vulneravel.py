"""
Exemplo DIDÁTICO de código VULNERÁVEL a SQL Injection.
NÃO use em produção. Serve para o GuardAI apontar o problema.
"""
import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    # PROBLEMA: a entrada do usuário é concatenada direto na query.
    # Um atacante pode digitar  ' OR '1'='1  e burlar a autenticacao.
    query = "SELECT * FROM usuarios WHERE username = '" + usuario + \
            "' AND password = '" + senha + "'"
    cursor.execute(query)

    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None
