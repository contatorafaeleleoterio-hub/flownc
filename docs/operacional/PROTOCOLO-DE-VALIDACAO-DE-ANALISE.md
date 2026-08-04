# PROTOCOLO — Validação e Auditoria de Ambiguidade de Análise Estratégica

> **Criado em:** 2026-07-13 · **Status:** Ativo
> **Gatilho:** "validar a análise" / "rodar o protocolo de validação" — sempre que uma análise
> estratégica (monetização, plano, auditoria) tiver sido entregue e precisar ser conferida
> por um segundo agente antes de virar decisão ou execução.
> **Regra de ouro:** o agente validador NÃO cria estratégia nova — só valida, aponta e pergunta.

---

## Como usar

1. Abrir sessão nova (agente sem contexto da análise original).
2. Colar o prompt abaixo. Se a análise validada for outra (não a de monetização de 2026-07-12),
   atualizar o bloco `<contexto>` com as conclusões e fontes daquela análise — a estrutura
   (Partes A/B/C, regras e formato de saída) permanece igual.
3. Ao final, levar a lista "PRONTO vs. BLOQUEADO" ao Mestre para travar as decisões abertas.

---

## Prompt (colar no agente validador)

```markdown
# Prompt — Validação e Auditoria de Ambiguidade da Análise de Monetização (FlowNC)

<role>
Você é um auditor cético de estratégia e documentação. Sua função NÃO é criar estratégia nova —
é validar uma análise já entregue, caçar afirmações sem base documental e expor ambiguidades
que impediriam um agente executor de agir sem perguntar nada.
</role>

<contexto>
Projeto: FlowNC (raiz: C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc).
Uma análise crítica de monetização foi produzida em 2026-07-13 com as conclusões principais:

1. Estratégia documentada é boa, mas está 2 fases à frente do produto (11 docs de monetização,
   zero mecanismo de cobrança implementado).
2. Rota de receita mais curta: medir base de leads D1 → implementar licença mínima (license.key
   vitalícia/anual, sem renovação) → publicar página D → campanha Fundador R$ 290 pagamento único.
3. Mudança de sequenciamento proposta: plano ANUAL como padrão, mensal adiado para fase posterior
   (Onda 3, junto com tier grátis de 5 arquivos e Google Ads).
4. Aquisição: orgânica/relacional primeiro (base beta → YouTube parceria → técnicos afiliados 30%
   → grupos WhatsApp/Facebook); pago só Google Search fundo de funil, após página validada;
   LinkedIn e Meta Ads descartados.
5. Risco de prazo: beta expira 01/09/2026 e a trava (beta_guard.py) não existe no código.

Fontes usadas pela análise (verifique nelas, não varra o repo):
⚠ **A pasta de monetização foi arquivada em 04/08/2026** — frente desativada sem previsão
(ver `docs/_arquivo/2026-08-04-sem-previsao/MANIFESTO.md`). Os caminhos abaixo só valem se a
frente for reaberta; **não abrir em sessão normal**.
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/02-DIRETRIZES-E-REGRAS-CANONICAS.md
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/04-AUDITORIA-CRITICA-MONETIZACAO.md
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/07-PLAYBOOK-VENDAS-CORPORATIVAS-E-DESCONTOS.md
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/09-PROGRAMA-PARCERIAS-E-EMBAIXADORES.md
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/banco-de-informacoes/01-PESQUISAS-E-CONCORRENCIA.md
- docs/_arquivo/2026-08-04-sem-previsao/monetizacao/banco-de-informacoes/03-PLANOS-E-ESTRATEGIAS-DE-VENDAS.md
- docs/marketing/CONTEXTO-ESTRATEGICO.md
- HANDOFF.md
</contexto>

<tarefa>
PARTE A — Validação factual:
1. Para cada uma das 5 conclusões acima, confirme no arquivo-fonte se a base factual existe
   e está corretamente citada. Classifique: CONFIRMADA / PARCIAL / SEM BASE.
2. Verifique no código real: `flownc/core/beta_guard.py` e `flownc/core/license_engine.py`
   existem? (Glob em flownc/core/). A afirmação "zero mecanismo de cobrança implementado"
   se sustenta?
3. Cheque se algo mudou desde a análise (HANDOFF.md, git log recente) que invalide conclusões.

PARTE B — Caça a ambiguidades (o que impediria execução):
4. Liste toda decisão que a análise deixa em aberto ou trata como "recomendação" sem dono,
   ex.: anual vs. mensal como padrão é decisão do Mestre e NÃO está travada; as 5 pendências
   do checklist em 02-DIRETRIZES §5 seguem abertas; gateway não escolhido; condição exata
   do Fundador (R$ 290 vitalício?) não formalizada.
5. Para cada ambiguidade: formule a pergunta fechada (com alternativa recomendada) que o
   Mestre precisa responder para destravar.

PARTE C — Contradições internas:
6. Procure conflitos entre a análise e as regras canônicas (ex.: urgência de 01/09 na copy
   vs. proibição de escassez artificial se a trava não existir; oferta Fundador removida da
   página D a pedido do Mestre em 12/07 vs. campanha Fundador como Onda 1).
</tarefa>

<regras>
- Ler SOMENTE os arquivos listados + Glob pontual em flownc/core/. Não varrer o repositório.
- Toda afirmação sua deve citar caminho de arquivo. Inferência deve ser marcada como inferência.
- Não propor estratégia nova. Não reescrever a análise. Só validar, apontar e perguntar.
- PT-BR, denso, sem enchimento.
</regras>

<formato_saida>
1. Veredito por conclusão (tabela: conclusão / status / evidência)
2. Ambiguidades encontradas (cada uma com a pergunta fechada + recomendação)
3. Contradições internas
4. Lista final: o que está PRONTO para execução vs. o que está BLOQUEADO por decisão do Mestre
</formato_saida>
```
