# Evidências do desafio

Pasta gerada pela automação de testes. Tudo aqui vem de execuções locais de laboratório.

| Caminho | Conteúdo |
|---------|----------|
| `screenshots/` | Prints automáticos do Cypress: login válido, senha inválida, injeção nos dois modos e endpoint de saúde. |
| `videos/` | Gravação de cada execução do Cypress (arquivos pesados, ignorados pelo Git). |
| `reports/` | Relatórios JUnit `junit-vulnerable.xml` e `junit-fixed.xml`, usados para montar a planilha. |
| `resultados.xlsx` | Planilha com os passos do desafio, modo executado, status, coluna **Sucesso** e caminho da evidência. |

## Como gerar

```powershell
npm install
npm run test:lab
```

O comando limpa as evidências antigas, sobe o servidor Flask no modo `vulnerable`, roda o Cypress, sobe no modo `fixed`, roda de novo e chama `scripts/build_xlsx.py`. Cada passo ganha um print por modo (por exemplo, `CT-03-injecao-sql-vulnerable.png` e `CT-03-injecao-sql-fixed.png`) e um vídeo por modo. Para rodar um modo apenas: `npm run test:lab:vulnerable` ou `npm run test:lab:fixed`.

## Colunas da planilha

`ID`, `Etapa do desafio`, `O que foi verificado`, `Insumo / comando`, `Modo`, `Status`, `Sucesso`, `Evidência`, `Detalhe`.

- **Sucesso** é `Sim`, `Não` ou `—` (não executado).
- **Evidência** aponta para o print correspondente em `screenshots/`.
- A aba **Resumo** traz data de geração, modos executados e contagens.
- Se `resultados.xlsx` estiver aberta no Excel, o script salva `resultados-novo.xlsx` e avisa no terminal — feche a planilha antes de renomear.

> ⚠️ O laboratório escuta apenas em `127.0.0.1`. O insumo de injeção existe somente como teste de regressão local; não use em sistema de terceiros.
