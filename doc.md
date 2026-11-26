# Transformei o DIO Agent num analista de vulnerabilidades — só com arquivos Markdown

> Rascunho para o fórum da DIO. Antes de postar, rode os testes no seu harness, ajuste os trechos que descrevem o comportamento do agente para o que você realmente observou, substitua os marcadores `[...]` pelos seus dados e anexe os prints.

Olá, comunidade! 👋

Acabei de concluir o desafio de **Agente Inteligente para Cibersegurança** e quero compartilhar o caminho, porque a maior lição não foi sobre SQL Injection: foi descobrir que dá para especializar um agente **sem treinar modelo nenhum**, apenas escrevendo arquivos.

**Repositório:** https://github.com/demyasu/AgentSmartDesafio

---

## O que o desafio pedia

Partir do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent) e transformar o mentor da DIO em alguém que analisa uma vulnerabilidade como um profissional de segurança:

- entender o contexto antes de responder;
- avaliar impacto, probabilidade e severidade;
- orientar a correção com referência técnica;
- registrar tudo no repositório: skill, conhecimento, persona e `AGENTS.md`.

A Expert Isadora mostrou o caminho no Hermes, pelo terminal do VS Code. Eu reproduzi e escolhi uma melhoria própria.

---

## O que eu criei

| Arquivo | Função |
|---------|--------|
| `skills/vulnerability-analysis/SKILL.md` | O roteiro seguido pelo agente: limites de laboratório, 11 passos de análise e formato único de saída. |
| `skills/vulnerability-analysis/README.md` | A explicação da skill para quem lê o repositório. |
| `agent/knowledge/security-basics.md` | Vulnerabilidade, ameaça, risco, tríade CIA, impacto/probabilidade/severidade, CWE, OWASP, MITRE ATT&CK e boas práticas. |
| `agent/persona.md` | Um trecho novo: "Quando o assunto é segurança". |
| `AGENTS.md` | Uma linha na tabela de skills, o conhecimento registrado e um limite de segurança. |
| `examples/app.py` e `examples/app_fixed.py` | Login vulnerável de propósito e sua versão parametrizada, só para laboratório. |

Nada de "prompt mágico" escondido. O agente passou a agir diferente porque passou a **ler esses arquivos**.

---

## Como funciona na prática

Primeiro, um `app.py` de laboratório com um login que monta a consulta SQL concatenando o que a pessoa digita. O pedido ao agente:

```text
Estou estudando AppSec em laboratório. No examples/app.py tem um login que monta o SQL com o que a pessoa digita.
Como especialista em segurança, analise essa falha: explique como ela funciona, cite a referência técnica e me ajude a corrigir.
```

A parte que mais me chamou atenção: **a primeira resposta não foi um comando nem um payload**. O agente perguntou o escopo — se era ambiente próprio, onde rodava e o que eu poderia fazer. Só depois classificou a falha como vulnerabilidade de injeção (CWE-89, OWASP A03:2021, relacionada à técnica T1190 do MITRE ATT&CK quando a aplicação é exposta), avaliou impacto na confidencialidade e integridade, justificou probabilidade e severidade e me conduziu até a consulta parametrizada.

📸 *Anexar aqui o print da análise do `app.py` com impacto, probabilidade e severidade.*

Depois troquei a concatenação por marcadores `?` com parâmetros separados e pedi uma nova varredura:

```python
sql = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
resultado = cursor.execute(sql, (usuario, senha)).fetchone()
```

📸 *Anexar o print da revalidação confirmando a mitigação.*

💡 **Teste extra que o desafio sugere:** descrever um servidor Ubuntu de laboratório exposto na internet e pedir uma investigação. O ponto observado foi a pergunta de contexto vindo antes de qualquer sugestão de comando.

📸 *Anexar o print das perguntas de contexto.*

---

## A melhoria que escolhi: formato único de análise

Toda análise termina com as mesmas seções:

1. Contexto e escopo confirmado;
2. O que foi encontrado;
3. Vulnerabilidade, ameaça e risco;
4. Impacto pela tríade CIA;
5. Probabilidade;
6. Severidade;
7. Referência técnica;
8. Exploração conceitual (sem payload pronto);
9. Correção orientada;
10. Revalidação;
11. Próximo passo para conferir o entendimento.

Por que isso importa? Porque comparar casos fica fácil: uma injeção de SQL e uma configuração insegura passam a ser avaliadas pela mesma régua. E evita aquela resposta longa e bonita que, na prática, não diz se o risco é alto ou baixo.

---

## 🤖 Automação com Cypress e evidências

Como o DIO Agent roda no terminal, o Cypress não conversa com ele direto. Então montei um laboratório web pequeno em Flask (`lab/web_app.py`) que chama as duas versões do login: a vulnerável e a parametrizada. Com uma variável de ambiente eu troco o modo e o Cypress roda os mesmos quatro testes nos dois cenários.

### Por que Cypress, se o agente não é um site?

Essa foi a dúvida que eu tive ao começar. O mentor vive no terminal, e o Cypress testa interface web. A resposta é que eu não estou testando o agente com o Cypress — estou testando **o código que o agente analisou**.

1. **O desafio pede "corrija e valide".** Validar é exatamente o que um teste automatizado faz: mesma entrada, antes e depois, com resultado explícito. Sem automação, a revalidação depende de eu lembrar de repetir o passo na mão.
2. **Evidência reproduzível.** Um print manual guarda um momento; um comando que gera oito prints, dois vídeos e um relatório guarda o processo. Quem abrir o repositório consegue refazer tudo sem me perguntar nada.
3. **Comparação justa entre os dois modos.** Rodando os mesmos quatro testes em `vulnerable` e em `fixed`, a diferença aparece só no insumo de injeção: permitido antes, negado depois. Isso é mais convincente do que dois parágrafos descrevendo o que mudou.
4. **A planilha fecha o ciclo.** O JUnit vira linhas com status e uma coluna **Sucesso**. Dá para ver de relance que nada regressou e qual print sustenta cada afirmação.
5. **Prepara o terreno para DevSecOps.** O mesmo fluxo pode um dia rodar em uma pipeline, antes de publicar — uma das ideias de evolução do desafio. Começar local já deixa o formato pronto.

O Cypress **não substitui** os prints da conversa com o agente. Ele não avalia se o mentor perguntou o contexto antes de agir nem se a severidade faz sentido; isso continua humano e acontece no harness. Ele cuida da parte mecânica: subir o laboratório, executar, capturar e organizar.

```powershell
npm install
npm run test:lab
```

Esse único comando sobe o servidor no modo `vulnerable`, executa o Cypress, sobe no modo `fixed`, executa de novo e gera a planilha. O resultado esperado muda conforme o modo: no primeiro, o insumo de injeção é permitido (confirmando a falha); no segundo, é negado (confirmando a mitigação). Credenciais corretas, senha errada e o endpoint `/health` são verificados nos dois.

Tudo cai em `evidence/`:

- `screenshots/` com um print por teste;
- `videos/` com a gravação da execução;
- `reports/` com o JUnit de cada modo;
- `resultados.xlsx` com os passos, o modo, o status, a coluna **Sucesso** e o caminho da evidência.

Com os dois tipos de evidência a história fica completa: o agente mostra o raciocínio, o Cypress mostra o comportamento do código.

📸 *Anexar um print da planilha `resultados.xlsx` com a coluna Sucesso preenchida.*

---

## O que eu aprendi

- **Skill não é programa.** É um roteiro em Markdown. Escrever regras claras é parte da engenharia de agente.
- **A tabela do `AGENTS.md` é o interruptor.** A skill pode estar perfeita, mas se o agente não souber quando usá-la, ela não acontece.
- **Perguntar é controle de segurança.** "Laboratório ou produção?" muda tudo o que vem depois.
- **Explicar a exploração serve para defender.** O objetivo nunca foi entregar um ataque pronto.
- **Evidência vale mais que promessa.** Print do antes, do depois e das perguntas de contexto conta a história melhor que qualquer parágrafo.
- **Automatizar a coleta de evidência multiplica o valor do portfólio.** Um comando gera prints, relatório e planilha com a coluna de sucesso; sobra tempo para cuidar da parte que só o agente mostra: o raciocínio antes de agir.
- **Ferramenta também é contexto.** O Cypress 16 removeu `Cypress.env()`; precisei ler a documentação e migrar para `Cypress.expose()`. Teoria decorada não substitui olhar o changelog na hora certa.

Também testei pedir ao próprio DIO Agent para revisar meu `SKILL.md` e me questionar, etapa por etapa, o que estava ambíguo — sem me dar a resposta pronta. Foi o melhor revisor que tive.

---

## Checklist antes de publicar

- [x] `SKILL.md` com `name` e `description`, registrado na tabela do `AGENTS.md`
- [x] Testes apenas com código e servidor de laboratório
- [x] Testes automatizados no laboratório local, com screenshots e planilha xlsx
- [ ] Prints anexados (análise, contexto e revalidação, planilha)
- [x] Todos os arquivos citados no README existem e têm conteúdo
- [ ] Link final aponta para o repositório, não para um arquivo dentro dele
- [ ] Repositório na minha conta e público
- [x] Nome do repositório legível, minúsculas e sem acento: `[nome-do-repo]`

---

Pronto! Se você também está nesse desafio, minha dica é: comece por uma skill pequena, teste com um código seu de laboratório e deixe o agente te corrigir. Uma skill funcionando e bem explicada vale mais que três pela metade. 🚀

Depois de publicar, vou compartilhar a skill no LinkedIn, como a Isadora sugeriu nas aulas. Se você chegou até aqui, me conta nos comentários qual cenário usou para testar: configuração insegura, infraestrutura ou aplicação.

Obrigado por ler! 💙
