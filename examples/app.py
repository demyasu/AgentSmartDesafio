"""Exemplo INTENCIONALMENTE VULNERÁVEL — use somente em laboratório próprio.

Este arquivo existe para o desafio de análise de vulnerabilidades. A senha é
concatenada diretamente na consulta SQL: é o defeito que a skill deve encontrar.
Nunca use este código em produção nem contra sistemas de terceiros.
"""

import sqlite3


def login(usuario: str, senha: str, db_path: str = "lab.db"):
    conexao = sqlite3.connect(db_path)
    cursor = conexao.cursor()

    # FALHA: a entrada da pessoa é colada dentro da instrução SQL.
    sql = (
        "SELECT id FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    resultado = cursor.execute(sql).fetchone()

    conexao.close()
    return resultado
