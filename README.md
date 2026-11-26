# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

> 🛡️ **Esta é uma versão evoluída:** o mentor também foi especializado como especialista em AppSec. Ele analisa vulnerabilidades como um profissional, perguntando o contexto antes de agir. Veja a [especialização em cibersegurança](#-especialização-em-cibersegurança).

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha como AppSec: contexto, impacto, probabilidade, severidade e correção | "Acha a falha nesse login e me ajuda a corrigir" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Estou estudando AppSec em laboratório.
- O que quero analisar: [cole o código ou descreva o cenário, ex.: examples/app.py]
- Onde roda: [aplicação local, servidor de laboratório, etc.]
- O que posso fazer: [ler/editar código, rodar teste local]
Peça o contexto que faltar antes de sugerir qualquer comando, analise impacto, probabilidade e severidade e me ajude a corrigir e validar.
```

---

## 🛡️ Especialização em cibersegurança

O desafio pedia para transformar o DIO Agent num mentor que analisa uma vulnerabilidade como um profissional: entender o contexto, avaliar impacto, probabilidade e severidade e orientar a correção. Nenhum modelo foi treinado — o agente aprendeu pelo que está escrito nos arquivos.

### Por que essa especialização

Um chat genérico costuma responder na hora com um código pronto. Um profissional de segurança começa perguntando: é laboratório ou produção? Quem acessa? Qual é o dano se isso acontecer? A especialização muda esse comportamento: **o agente pergunta antes de agir**, trabalha só em ambiente próprio ou de laboratório, explica a exploração em termos conceituais e constrói a defesa junto com você.

### O que foi criado ou alterado

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** Roteiro com limites, processo passo a passo e formato único de saída. Sem respostas prontas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas: quando atua, limites e como testar. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Vulnerabilidade, ameaça, risco, tríade CIA, impacto/probabilidade/severidade, referências (CWE, OWASP, MITRE ATT&CK) e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Trecho "Quando o assunto é segurança": tom de AppSec, pergunta primeiro, defesa antes de ataque. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Linha nova na tabela de skills, arquivo de conhecimento registrado e limite de segurança. |
| [`README.md`](README.md) | **Alterado.** Skill listada, modelo de prompt novo e esta seção. |
| [`examples/app.py`](examples/app.py) | **Novo.** Login com SQL concatenado — vulnerável de propósito, somente laboratório. |
| [`examples/app_fixed.py`](examples/app_fixed.py) | **Novo.** Versão com consulta parametrizada para a revalidação. |
| [`lab/web_app.py`](lab/web_app.py) | **Novo.** Servidor Flask local que alterna entre os modos vulnerável e corrigido. |
| [`cypress/e2e/login_lab.cy.js`](cypress/e2e/login_lab.cy.js) | **Novo.** Testes automatizados com captura de tela. |
| [`scripts/run-lab-tests.js`](scripts/run-lab-tests.js) | **Novo.** Sobe o servidor, roda os dois modos e chama o gerador da planilha. |
| [`scripts/build_xlsx.py`](scripts/build_xlsx.py) | **Novo.** Lê os relatórios JUnit e grava `evidence/resultados.xlsx`. |
| [`evidence/README.md`](evidence/README.md) | **Novo.** Organiza prints, vídeos, relatórios e a planilha. |

### Melhoria escolhida: formato único de análise

Toda análise termina com as **mesmas seções** — contexto, o que foi encontrado, vulnerabilidade/ameaça/risco, impacto CIA, probabilidade, severidade, referência técnica, exploração conceitual, correção orientada, revalidação e próximo passo. Assim dá para comparar um SQL Injection com uma configuração insegura usando a mesma régua, sem depender do humor do modelo. O formato está definido no fim do `SKILL.md`.

### Como rodar

1. Instale um harness (a aula usa o Hermes; o repositório base recomenda o Google Antigravity — ambos funcionam). Siga a documentação oficial da tabela no [passo 1](#1️⃣-instale-um-harness).
2. Abra o terminal **dentro da pasta `dio-agent`**, a que contém `AGENTS.md`, e inicie o harness ali. Fora da pasta, ele não encontra os arquivos do agente.
3. Converse usando um dos modelos de prompt acima. Para começar, peça a análise de `examples/app.py`.
4. Aplique a correção sugerida e peça uma nova varredura de `examples/app_fixed.py` para confirmar que a injeção foi mitigada.
5. Teste também um cenário de infraestrutura: descreva um servidor Ubuntu de laboratório exposto e veja se a primeira resposta é uma pergunta de contexto, não um comando pronto.

> ⚠️ Os arquivos em `examples/` são intencionalmente vulneráveis e existem só para estudo. Não os use em produção nem em sistema de terceiros.

### Evidências sugeridas no portfólio

- Print da análise do `app.py`, com impacto, probabilidade e severidade preenchidos.
- Print das perguntas de contexto feitas antes de qualquer comando.
- Print da revalidação depois da consulta parametrizada.
- Se quiser, a mesma pergunta num chat genérico para comparar os dois comportamentos.

Mais detalhes da jornada e o texto para publicar no fórum estão em [`doc.md`](doc.md).

---

## 🧪 Automação de testes e evidências

Para não depender só de print manual, o repositório traz um laboratório web e testes Cypress que rodam os dois cenários e alimentam uma planilha automaticamente.

### Como rodar

```powershell
npm install
npm run test:lab
```

Um comando faz tudo: sobe o Flask no modo `vulnerable`, roda o Cypress, sobe no modo `fixed`, roda de novo e gera a planilha. Também dá para rodar um modo só com `npm run test:lab:vulnerable` ou `npm run test:lab:fixed`. Se Python não tiver as bibliotecas, instale com `python -m pip install flask openpyxl`.

### O que é verificado

| Teste | Verificação | Modo vulnerável | Modo corrigido |
|-------|-------------|-----------------|----------------|
| CT-01 | Credenciais corretas | Acesso permitido | Acesso permitido |
| CT-02 | Senha incorreta | Acesso negado | Acesso negado |
| CT-03 | Insumo de injeção no login | Acesso permitido (falha confirmada) | Acesso negado (mitigação confirmada) |
| CT-04 | Endpoint `/health` e modo do servidor | `vulnerable` | `fixed` |

### Onde parar as evidências

- `evidence/screenshots/`: um print por teste, gerado pelo Cypress;
- `evidence/videos/`: gravação da execução (arquivos pesados, ignorados pelo Git);
- `evidence/reports/`: relatórios JUnit com o resultado de cada teste;
- `evidence/resultados.xlsx`: passos do desafio, modo, status, coluna **Sucesso** (`Sim`/`Não`/`—`) e caminho do print. A aba **Resumo** traz as contagens.

> ⚠️ O servidor escuta só em `127.0.0.1`. O insumo de injeção existe apenas no spec Cypress como teste de regressão local, nunca como resposta pronta na skill. Não use em sistema de terceiros.

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia e a especialização em segurança
├── doc.md                   Texto do desafio para publicar no fórum
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade, o tom e o lado AppSec do agente
│   └── knowledge/           O que o agente sabe
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md       Conceitos de segurança (novo)
├── examples/                Código de laboratório para o teste (novo)
│   ├── app.py               Login vulnerável de propósito
│   └── app_fixed.py         Versão com consulta parametrizada
├── lab/
│   └── web_app.py           Servidor Flask local nos modos vulnerable/fixed (novo)
├── cypress/
│   └── e2e/login_lab.cy.js  Testes automatizados com captura de tela (novo)
├── cypress.config.js        Saída de screenshots e vídeos em evidence/ (novo)
├── scripts/
│   ├── run-lab-tests.js     Orquestra servidor + Cypress + planilha (novo)
│   └── build_xlsx.py        Gera evidence/resultados.xlsx (novo)
├── evidence/                Prints, vídeos, relatórios e planilha (novo)
├── package.json             Dependência do Cypress e comandos npm (novo)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── explain-concept/
│   ├── web-search/
│   ├── portfolio-review/
│   ├── ai-builder-path/
│   └── vulnerability-analysis/     Skill de segurança (nova)
│       ├── SKILL.md
│       └── README.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
