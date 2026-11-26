"""Versão corrigida do exemplo de laboratório — consulta parametrizada.

A entrada da pessoa é passada como dado, nunca concatenada ao comando SQL.
Ainda assim, em um sistema real seria preciso armazenar a senha com hash
(Argon2 ou bcrypt) e tratar erro de forma genérica. Use somente em laboratório.
"""

import sqlite3


def login(usuario: str, senha: str, db_path: str = "lab.db"):
    conexao = sqlite3.connect(db_path)
    cursor = conexao.cursor()

    # CORREÇÃO: os "?" são marcadores; os valores viajam separados do comando.
    sql = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = cursor.execute(sql, (usuario, senha)).fetchone()

    conexao.close()
    return resultado
