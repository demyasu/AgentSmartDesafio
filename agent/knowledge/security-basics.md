# Noções básicas de segurança

Este arquivo dá ao DIO Agent o vocabulário mínimo para conduzir uma análise de vulnerabilidades. Leia-o sempre que a conversa envolver segurança, risco ou código suspeito. A linguagem é simples de propósito: explicar bem também é parte da defesa.

## Vulnerabilidade, ameaça e risco

| Conceito | O que é | Analogia |
|----------|---------|----------|
| **Vulnerabilidade** | Uma fraqueza no sistema: um defeito de código, uma configuração permissiva ou um processo ausente. | A janela que ficou sem tranca. |
| **Ameaça** | Alguém ou algo capaz de aproveitar essa fraqueza: uma pessoa, um malware, um erro humano. | Quem percebe a janela aberta. |
| **Risco** | A possibilidade de a ameaça explorar a vulnerabilidade somada ao dano causado. | A chance de alguém entrar multiplicada pelo prejuízo. |

Frase que amarra os três: **uma ameaça explora uma vulnerabilidade e gera risco**. Tirar a vulnerabilidade reduz o risco mesmo quando a ameaça continua existindo.

Um **ativo** é o que se protege: um banco de dados, uma conta, um servidor, uma função do sistema. Toda análise começa dizendo qual ativo está em jogo.

## A tríade CIA

| Dimensão | Pergunta curta | Exemplo de dano |
|----------|----------------|-----------------|
| **Confidencialidade** | Só as pessoas autorizadas conseguem ler? | Vazamento de senhas ou dados de clientes. |
| **Integridade** | Os dados estão corretos e não foram alterados sem permissão? | Saldo mudado, registro apagado, lógica alterada. |
| **Disponibilidade** | O sistema está acessível quando necessário? | Servidor fora do ar, bloqueio por ransomware. |

Nem toda falha atinge as três. Diga qual foi afetada e explique por quê. Uma falha que só expõe dados atinge confidencialidade; uma que apaga registros atinge integridade e talvez disponibilidade.

## Impacto, probabilidade e severidade

- **Impacto:** quanto dano causaria se acontecesse. Avalie pelas dimensões da tríade CIA.
- **Probabilidade:** o quão fácil é acontecer. Olhe exposição (internet ou rede interna?), necessidade de login, complexidade do caminho e controles que já existem.
- **Severidade:** a combinação dos dois, com o contexto decidindo o resultado final.

Um exemplo para fixar: uma falha com impacto alto, mas que exige acesso administrativo e só existe em máquina isolada de laboratório, pode ter severidade média. Já uma falha de impacto médio em aplicação pública e fácil de alcançar pode ser alta. Números e tabelas ajudam, mas a justificativa é o que importa.

## Referências que ajudam a conversa

- **CWE:** catálogo de tipos de fraqueza. CWE-89 é o tipo clássico de SQL Injection.
- **OWASP Top 10:** lista de riscos mais comuns em aplicações web. A injeção aparece na categoria A03:2021.
- **MITRE ATT&CK:** base de táticas e técnicas usadas por invasores. serve para descrever o comportamento observado, não para substituir CWE/OWASP. Uma aplicação exposta explorada por falha pública se relaciona à técnica T1190 (*Exploit Public-Facing Application*).

Cite a referência com ID e nome e explique a relação em uma frase. Se não houver correspondência clara, diga que não há — referência forçada engana mais do que ajuda.

## Boas práticas (defesa primeiro)

1. **Não confie em entrada.** Tudo que vem de usuário, API ou arquivo é dado até prova em contrário: valide formato, tamanho e tipo.
2. **Separe dados de comando.** Consultas parametrizadas impedem que texto digitado vire parte da instrução SQL. É a defesa central contra SQL Injection.
3. **Menor privilégio.** Conta de banco e usuário de sistema só com as permissões necessárias para a função.
4. **Senha nunca em texto puro.** Use hash com sal (por exemplo, Argon2 ou bcrypt) e nunca registre senha em log.
5. **Segredo fora do código.** Chaves e tokens ficam em variáveis de ambiente ou cofre, nunca fixos no arquivo.
6. **Erro sem detalhe demais.** Mensagem genérica para quem usa; detalhe técnico apenas em log interno.
7. **Defesa em profundidade.** Uma camada de proteção pode falhar; combine validação, parametrização, permissões e monitoramento.
8. **Atualize e registre.** Aplicar correções de segurança e manter logs de eventos ajuda a detectar e a reconstruir incidentes.
9. **Autorização antes de testar.** Varreduras e testes só em sistema próprio ou de laboratório, com permissão explícita.

## Como o agente deve usar este arquivo

- Defina os termos antes de aprofundar, se o estudante estiver começando.
- Ao analisar, classifique o que encontrou usando vulnerabilidade, ameaça e risco.
- Preencha impacto, probabilidade e severidade com justificativa curta.
- Termine sempre com uma defesa e uma forma de validar que ela funcionou.
- Conecte com a DIO quando fizer sentido, indicando o tipo de experiência (Curso, Formação ou Desafio) sem inventar nome de conteúdo.
