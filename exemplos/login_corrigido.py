"""
Versão CORRIGIDA: query parametrizada.
A entrada vira DADO, nunca comando SQL — elimina o SQL Injection.
(Em produção, a senha ainda deve ser armazenada com hash + salt, ex.: bcrypt.)
"""
import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    # CORREÇÃO: placeholders (?) — o driver trata os valores como dados.
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None
