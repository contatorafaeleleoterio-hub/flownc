# Análise dos padrões de trabalho do Mestre — 2026-07-19

Execução do **PROTOCOLO-AUDITORIA-PADROES v1.1**. Janela: sessões de **2026-07-04 → 2026-07-21** (desde a última auditoria, `ANALISE-PADROES-DE-TRABALHO-2026-07-03.md`). Extração via `tools/extrair_mensagens_mestre.py --desde 2026-07-04 --so-atrito` + o que o Mestre corrigiu diretamente na sessão de 19/07 (entrega interativa + Explorer R4). **Nada foi aplicado aos arquivos de regra — só proposta; aprovação item a item.**

## 1. Padrões de falha mais recorrentes do modelo (nesta janela)

1. **Fabricar achado/correção para "encher lista" numa revisão.** Duas ocorrências independentes: 16/07 ("NÃO decidir sozinho uma correção nova… sinalizar ao Mestre em vez de inventar") e 20/07 ("não invente achado pra encher lista… se não achar defeito real, diga 'ok' e siga"). O modelo tende a produzir problemas onde não há, numa tarefa de revisão/auditoria. **Novo — nenhuma regra cobre.**
2. **Abrir subagentes em paralelo por padrão.** 05/07 ("não faça de uma forma que vai gastar muitos tokens acionando vários agentes… faça você mesmo passo a passo"). Coberto só por memória (`auditoria-codigo-sem-fanout-subagentes`, `pesquisa-token-eficiente`), **não por regra escrita**.
3. **Perguntar caminho quase-óbvio.** 19/07 ("você não deveria nem perguntar sobre isso, já que o explorador faz exatamente isso"). **Resolvido nesta sessão** (regra "Quase óbvia" no CLAUDE.md global).
4. **Entrega em texto difícil de mapear.** 19/07 (o Mestre pediu formato visual com decisões clicáveis). **Resolvido nesta sessão** (Entrega Interativa v2).
5. **Não verificar a mesma falha em outros pontos.** 05/07 ("Piracicaba SP errado, mude para Joinville SC, verifique em outros pontos essa informação"). Ecoa a lição de 17/07 (grepar o repo inteiro após mover pasta). Recorrente, **só em LESSONS, não em regra**.

## 2. Orientação vs. autonomia esperada

- **Mais autonomia, não menos:** 20/07 (vídeo) — "qualquer decisão de produto, copy, técnica ou de sequência é sua para tomar e justificar — não vai voltar pergunta de múltipla escolha". Reforça o eixo do audit anterior: decidir e apresentar, com justificativa curta.
- **Fronteira que precisa ficar explícita (não é conflito):** o Mestre **quer** confirmação em questão **factual/de entendimento** — 05/07 ("me pergunte para ter certeza"), 17/07 ("confirme o que entendeu"). A regra nova "quase óbvia = não perguntar" vale só para **caminho técnico/de produto de baixo risco e reversível** — nunca para dado factual, entendimento de escopo, ou algo irreversível. Registrar a fronteira para a regra nova não invadir esse território.
- **"Registre e aguarde":** 21/07 — quando o Mestre manda só registrar algo e esperar, não emendar execução. Já coberto por "pausar por etapa" + "documentar ≠ implementar".

## 3. Instruções repetidas

1. Copy/texto **curto e direto, sem história** (17/07) — domínio marketing, já nos contratos `docs/marketing/`.
2. Anonimato do produto — "nenhuma menção ao criador" (17/07) — já na estratégia da LP.
3. Economia de tokens — persiste (05/07); a novidade é o ângulo anti-fan-out (§1.2).
4. "Abordagem disponível ≠ regra" — linguagem de contexto (pode/está disponível), nunca de obrigação (deve) para algo que o Mestre não quer normatizar (20/07, plano hierarquia-propósito).
5. Não descartar versão antiga sem permissão (05/07, "não quero que descarte a v1").

## 4. Expectativas implícitas (a explicitar)

- **Revisão honesta:** "ok" é uma resposta válida e esperada; a régua é achar defeito **real**, não preencher um relatório.
- **Feedback visual vivo nos controles:** 19/07 (obs D4) — um controle que ajusta um valor deve mostrar o efeito na hora (o número do slider apareceu no tamanho escolhido). Detalhe de UI, já aplicado ao painel de entrega.
- **Um erro factual encontrado presume irmãos** — corrigir a instância e varrer as demais no mesmo passo.

## 5. Princípios propostos (delta desta janela — só o que muda)

1. **Revisão não inventa defeito.** Em tarefa de revisar/auditar/conferir, reportar honestamente — "ok" quando não há defeito real; quando em dúvida, **sinalizar**, nunca fabricar correção nem encher lista.
2. **Fazer você mesmo, sem fan-out.** Não abrir subagentes em paralelo por padrão; executar passo a passo. Subagente/paralelismo só quando a tarefa realmente exige — economia de tokens é orçamento.
3. **Achou um erro factual → varra os irmãos.** Ao corrigir um dado/rótulo errado, procurar as mesmas ocorrências no resto do repo antes de dar por resolvido.
4. **Abordagem disponível ≠ regra.** Ao documentar algo que o Mestre não quer normatizar, usar linguagem de contexto ("pode", "está disponível"), nunca de obrigação ("deve", "toda X parte de").
5. **Fronteira da "decisão quase óbvia":** a dispensa de perguntar vale só para caminho técnico/de produto reversível e de baixo risco — dado factual, entendimento de escopo e irreversível continuam exigindo confirmação.

## 6. Comparação com a auditoria de 2026-07-03

**Já resolvido desde a última vez:**
- Regra global de acompanhamento de plano (índice numerado + modelo mínimo + riscar) — no CLAUDE.md global. ✅
- Decisão quase-óbvia não vira pergunta — **adicionada nesta sessão** (19/07). ✅
- Regra nova sai com prompt de conferência — **adicionada nesta sessão**. ✅
- Entrega interativa como formato — evoluída para **v2** (blocos tipados, decisões clicáveis) nesta sessão. ✅

**Persiste apesar de regra/memória existir:**
- Economia de tokens (rule "ler só o necessário" existe) — reincide via fan-out de subagentes → vira §5.2.
- Anti-regressão/patrimônio (memória `mestre-padroes-operacionais`) — instância nova "não descartar v1" (05/07); a regra existe em nível de memória, não no CLAUDE.md global.

**Genuinamente novo:**
- §5.1 (revisão não inventa defeito) — 2 ocorrências, sem cobertura.
- §5.4 (abordagem ≠ regra) e §5.5 (fronteira do "quase óbvio").

**CONFLITO:** nenhum direto. Uma **fronteira** a registrar (§2, §5.5) para a regra nova "quase óbvia" não colidir com o desejo de confirmação em questões factuais.

## 7. Bloco pronto para colar (delta — indicar arquivo de cada linha)

Cada item precisa de aprovação **separada** do Mestre (ver painel de entrega). Destino entre colchetes.

```markdown
# [~/.claude/CLAUDE.md global · seção Execução]
- **Revisar não é inventar defeito:** em tarefa de revisão/auditoria/conferência, reportar honestamente — "ok" quando não há defeito real; em dúvida, sinalizar ao Mestre, nunca fabricar correção nem encher lista.
- **Sem fan-out por padrão:** não abrir subagentes em paralelo salvo necessidade real; fazer você mesmo, passo a passo (tokens são orçamento).

# [~/.claude/CLAUDE.md global · seção Decisão, sob "Quase óbvia"]
- Fronteira: a dispensa de perguntar vale só para caminho técnico/de produto reversível e de baixo risco. Dado factual, entendimento de escopo e ação irreversível continuam exigindo confirmação ("confirme o que entendeu", "me pergunte pra ter certeza").

# [./CLAUDE.md projeto · Conventions]
- Ao corrigir um dado/rótulo errado, varrer o repo inteiro pelas mesmas ocorrências antes de dar por resolvido (não só o arquivo óbvio).
- "Abordagem disponível ≠ regra": ao documentar algo que o Mestre não quer normatizar, usar linguagem de contexto ("pode", "está disponível"), nunca de obrigação ("deve").
```

---
**Resultado (2026-07-19):** D1–D5 **todas aprovadas pelo Mestre** via painel de entrega e **aplicadas** — D1/D2/D3 em `~/.claude/CLAUDE.md` (Execução + Decisão), D4/D5 em `./CLAUDE.md` (Conventions). Nenhuma candidata descartada.
