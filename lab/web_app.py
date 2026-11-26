"""Servidor web de LABORATÓRIO para os testes automatizados do desafio.

Dois modos, escolhidos pela variável de ambiente LAB_MODE:

- ``vulnerable``: usa ``examples/app.py`` (SQL concatenado) — confirma a falha;
- ``fixed``: usa ``examples/app_fixed.py`` (consulta parametrizada) — confirma a mitigação.

O servidor escuta apenas em 127.0.0.1. Nunca exponha este app à internet.
"""

import os
import sqlite3
import sys
from pathlib import Path

from flask import Flask, jsonify, render_template_string, request

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # permite importar examples/ ao rodar lab/web_app.py

from examples.app import login as login_vulneravel
from examples.app_fixed import login as login_corrigido

DB_PATH = ROOT / "lab" / "lab.db"
MODE = os.getenv("LAB_MODE", "vulnerable").strip().lower()

if MODE not in {"vulnerable", "fixed"}:
    raise SystemExit("LAB_MODE deve ser 'vulnerable' ou 'fixed'.")

app = Flask(__name__)


def preparar_banco() -> None:
    """Cria um usuário de teste. Dados fictícios, apenas para laboratório."""
    with sqlite3.connect(DB_PATH) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS usuarios "
            "(id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha TEXT)"
        )
        conexao.execute(
            "INSERT OR IGNORE INTO usuarios (usuario, senha) VALUES (?, ?)",
            ("analista", "senha123"),
        )


preparar_banco()

PAGINA = """
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <title>Laboratório de login</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 420px; margin: 3rem auto; }
    label { display: block; margin-top: 1rem; }
    input { width: 100%; padding: .5rem; box-sizing: border-box; }
    button { margin-top: 1.2rem; padding: .6rem 1.2rem; }
    [data-testid="resultado"] { color: #0b5d1e; }
  </style>
</head>
<body>
  <h1>Laboratório de login</h1>
  <p>Modo: <strong data-testid="modo">{{ modo }}</strong></p>
  <form>
    <label>Usuário
      <input data-testid="usuario" name="usuario" value="analista">
    </label>
    <label>Senha
      <input data-testid="senha" name="senha" type="password">
    </label>
    <button data-testid="entrar" type="button">Entrar</button>
  </form>
  <p>Resultado: <strong data-testid="resultado">—</strong></p>
  <script>
    document.querySelector('[data-testid="entrar"]').addEventListener('click', async () => {
      const usuario = document.querySelector('[data-testid="usuario"]').value;
      const senha = document.querySelector('[data-testid="senha"]').value;
      const resposta = await fetch('/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ usuario, senha })
      });
      const dados = await resposta.json();
      const alvo = document.querySelector('[data-testid="resultado"]');
      alvo.textContent = dados.mensagem;
      alvo.dataset.status = dados.ok ? 'ok' : 'negado';
    });
  </script>
</body>
</html>
"""


@app.get("/health")
def health():
    """Endpoint usado pelo orquestrador para saber quando o servidor subiu."""
    return jsonify({"status": "ok", "modo": MODE})


@app.get("/")
def index():
    return render_template_string(PAGINA, modo=MODE)


@app.post("/login")
def login_route():
    dados = request.get_json(silent=True) or {}
    usuario = str(dados.get("usuario", ""))
    senha = str(dados.get("senha", ""))

    funcao = login_vulneravel if MODE == "vulnerable" else login_corrigido
    try:
        registro = funcao(usuario, senha, str(DB_PATH))
    except sqlite3.Error as erro:
        return jsonify(
            {
                "ok": False,
                "mensagem": "Erro de SQL no laboratório",
                "detalhe": str(erro),
                "modo": MODE,
            }
        )

    return jsonify(
        {
            "ok": registro is not None,
            "mensagem": "Acesso permitido" if registro else "Acesso negado",
            "modo": MODE,
        }
    )


if __name__ == "__main__":
    print(f"Laboratório no modo '{MODE}' em http://127.0.0.1:5000 — uso local apenas.")
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
