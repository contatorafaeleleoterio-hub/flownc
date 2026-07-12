# Protocolo de Auditoria de Padrões (v1.1)

Protocolo recorrente pra repetir o exercício da análise de 2026-07-03: ler sessões recentes do Claude Code, achar atrito ou regressão que as regras atuais não estão pegando, e propor ajuste ao arquivo de regras — sem reescrever tudo do zero a cada vez.

**Não confundir com o [`PROTOCOLO-AUDITORIA-CLAUDE-MD`](PROTOCOLO-AUDITORIA-CLAUDE-MD.md):** aquele **reestrutura** o arquivo de regras (corta gordura, move pra `.claude/rules/`, instala hooks). Este aqui **descobre padrões novos** a partir das sessões pra alimentar as regras. Um limpa o recipiente; o outro traz o conteúdo novo. Rodam separados.

## Como invocar

No início de uma sessão nova, dentro do projeto:

```
Rode o PROTOCOLO-AUDITORIA-PADROES (últimas 20 sessões).
```

## Quando rodar

- **Automático:** a cada 15–20 sessões de trabalho ativo ou a cada 3–4 semanas — o que vier primeiro.
- **Manual:** a qualquer momento que o Mestre sentir atrito repetido, sem esperar o ciclo.
- **Por evento (opcional):** ao fechar uma fase grande do PROTOCOLO-MESTRE.

Escopo por projeto — começa pelo FlowNC, de onde saiu a análise original. Se um padrão aparecer em mais de um projeto, vira candidato a regra global no `~/.claude/CLAUDE.md`; senão, fica registrado como candidato até se confirmar.

## Caminhos fixos (confirmados nesta v1.1)

| O quê | Onde |
|---|---|
| Transcripts das sessões | `~/.claude/projects/C--Users-USUARIO-Desktop-Projetos-Sistema-verificador-codigos-cnc/*.jsonl` (um por sessão) |
| Extrator reaproveitável | `tools/extrair_mensagens_mestre.py` |
| Análise anterior (referência de estrutura) | `docs/PLANEJAMENTO/ANALISE-PADROES-DE-TRABALHO-2026-07-03.md` |
| Artefato de saída | `docs/PLANEJAMENTO/ANALISE-PADROES-DE-TRABALHO-[AAAA-MM-DD].md` |
| Arquivo de regras (alvo das propostas) | `~/.claude/CLAUDE.md` (global) · `./CLAUDE.md` (projeto) · `./CLAUDE.local.md` (pessoal) |
| Este protocolo | `docs/operacional/PROTOCOLO-AUDITORIA-PADROES-v1.0.md` |

Padrão de nome do artefato: mantém `ANALISE-PADROES-DE-TRABALHO-[AAAA-MM-DD].md` (o mesmo da análise original — não criar segunda convenção).

## Método de extração (o buraco da v1.0 — resolvido)

Rodar o extrator já pronto (filtra `type=user`, descarta `tool_result` e blocos `<system-reminder>`/`<command-*>`, imprime só o que o Mestre digitou/ditou):

```bash
# janela por nº de sessões:
flownc/.venv/Scripts/python.exe tools/extrair_mensagens_mestre.py --n 20

# ou desde a última auditoria:
flownc/.venv/Scripts/python.exe tools/extrair_mensagens_mestre.py --desde 2026-07-03

# pré-filtrar só sinais de correção/atrito (economia de tokens):
flownc/.venv/Scripts/python.exe tools/extrair_mensagens_mestre.py --n 20 --so-atrito
```

Saída = mensagens agrupadas por sessão/data, prontas pra classificar. Nunca reconstruir isso na mão.

## Orçamento de tokens

Ler N sessões inteiras é caro. Prioridade:

1. Ler primeiro o arquivo de regras atual (`~/.claude/CLAUDE.md` + `./CLAUDE.md`) — o que já é regra não precisa ser redescoberto.
2. Rodar `--so-atrito` primeiro; só cair pra `--n 20` cheio quando um sinal isolado ficar ambíguo.
3. Abrir a sessão inteira no transcript só quando precisar do contexto ao redor de uma mensagem específica.

## Passos

1. Confirmar a janela: N sessões do gatilho, ou `--desde` a data da última auditoria.
2. Extrair as mensagens do Mestre com o `tools/extrair_mensagens_mestre.py`.
3. Ler as regras atuais (global + projeto) antes de classificar.
4. Classificar cada padrão em um de quatro tipos: **falha recorrente nova** / **falha já coberta por regra existente mas que continua acontecendo** / **instrução nova ainda sem virar regra** / **expectativa implícita nova**.
5. Cruzar com as regras atuais. Padrão novo que contradiz regra existente → marcar **CONFLITO** e apresentar as duas leituras ao Mestre — não decidir sozinho qual prevalece.
6. Gerar o artefato de saída (formato abaixo). **Nunca aplicar mudança direto no arquivo de regras nesta etapa — só propor.**
7. Aprovação item a item — o Mestre aprova cada mudança separadamente, não em bloco.
8. Mesclar sem duplicar: regra existente é atualizada in loco, não vira segunda entrada parecida. Incrementar a versão do arquivo de regras se ele tiver versão.

## Formato de saída

Um arquivo por execução, seguindo a estrutura da análise de 2026-07-03 (6 seções: padrões de falha · orientação vs. autonomia · instruções repetidas · expectativas implícitas · princípios propostos · bloco pronto pra colar), **mais uma seção nova**:

- **Comparação com a auditoria anterior** — o que já foi resolvido desde a última vez, o que persiste apesar da regra existir, o que é genuinamente novo.

O bloco "pronto pra colar" de cada execução é um **delta** — só o que muda — não uma reescrita do arquivo de regras inteiro. Indicar em qual arquivo cada linha do delta entra (global / projeto / local).

## Critério de aceite

Cada execução produz um artefato comparável ao anterior, separa claramente novo / recorrente / já resolvido, sinaliza CONFLITO em vez de resolver sozinho, e não toca no arquivo de regras sem aprovação explícita item a item.

---
*v1.1 (2026-07-12) — método de extração, caminhos e nomeação resolvidos; distinção do `PROTOCOLO-AUDITORIA-CLAUDE-MD` explicitada; gatilho de invocação e uso do extrator `tools/extrair_mensagens_mestre.py` adicionados. Se o processo do protocolo mudar (não só as regras que ele gera), incrementar a versão.*
