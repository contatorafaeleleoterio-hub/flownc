# MANIFESTO — Arquivamento de 2026-08-04 (itens sem previsão)

> **Motivo geral:** ordem do Mestre — a janela de contexto estava sendo consumida por documentos
> inativos, com citações irrelevantes ou já superadas. Regra adotada: **a memória de leitura só
> guarda o que está em uso.**
>
> **Nada foi apagado.** Tudo veio por `git mv` (histórico e `git log --follow` preservados).
> Esta pasta está fora do grafo (`.graphifyignore` cobre `docs/**/_arquivo/`) e **não deve ser
> lida** em sessão normal.
>
> **Para restaurar:** `git mv` de volta ao caminho original desta tabela.

---

## Bloco 1 — Debate de monetização (Protocolo PDAA)

**Status: DESATIVADO SEM PREVISÃO, por ordem do Mestre (04/08/2026).**

O debate multiagente estava em andamento (fase 3b, aguardando o Arquiteto) e foi encerrado.
Não deve aparecer em leitura nenhuma como trabalho em curso.

| Origem | Destino |
|---|---|
| `docs/monetizacao/Planejamento/00-GUIA-RAPIDO.md` | `monetizacao/Planejamento/` |
| `docs/monetizacao/Planejamento/01-PROTOCOLO-MULTIAGENTE-V2.md` | idem |
| `docs/monetizacao/Planejamento/02-PROMPT-AGENTE-ARQUITETO.md` | idem |
| `docs/monetizacao/Planejamento/03-PROMPT-AGENTE-AUDITOR.md` | idem |
| `docs/monetizacao/Planejamento/04-PROMPT-AGENTE-JUIZ.md` | idem |
| `docs/monetizacao/Planejamento/05-ARENA-DE-DEBATE.md` | idem |
| `docs/monetizacao/Planejamento/06-PAINEL-ACOMPANHAMENTO.html` | idem |
| `docs/monetizacao/Planejamento/07-VALIDACAO-E-FONTES.md` | idem |
| `docs/monetizacao/Planejamento/PROMPTS-DE-INICIO.md` | idem |

> **Nota técnica para quem um dia reabrir isto.** A fase 3a do debate foi decidida sobre uma
> premissa que **caiu no mesmo dia do arquivamento**. O Orquestrador vetou o argumento do
> Auditor ("o uso é episódico, logo não há recorrência para sustentar MRR") citando
> `02-CONTEXTO-FLOWNC.md §1.1` — *"substituir o bloco de notas no dia a dia"* — e reclassificou
> a premissa dele como **CONTRADITA**.
>
> Em 04/08/2026 a descoberta com o Mestre reescreveu esse trecho: um editor é útil em
> **30–40% do tempo**, e no workflow padrão quase nada precisa ser editado
> (`14-ROTINA-REAL-DO-OPERADOR.md` §2.3–2.4). **O Auditor estava mais certo que o Juiz**, e o
> cenário de churn por abandono volta a ser questão aberta.
>
> Se o debate for retomado, ele **recomeça daí** — não da fase 3b.

---

## Bloco 2 — Restante de monetização

**Status: SEM PREVISÃO.** Era o item 8 da `FILA.md` (⏸️ futuro). Movido inteiro, incluindo
`11-DECISOES-MODELO-FREEMIUM.md`: uma decisão sem o material que a fundamentou é pior que
nenhuma. Quando monetização voltar, volta o pacote completo.

| Origem | Destino |
|---|---|
| `docs/monetizacao/` (00 a 12, `analise-teto-lote-e-editor-2d.html`, `banco-de-informacoes/`) | `monetizacao/` |

Conteúdo: inventário, diretrizes canônicas, refinamento de pendências, auditoria crítica, spec
de licenciamento offline, EULA, playbook de vendas, plano de retenção, programa de parcerias,
política de suporte/SLA, decisões do freemium, contexto da decisão, banco de informações
(pesquisas, concorrência, fontes, acervo de copy).

---

## Bloco 3 — Planos parados sem citação em guia vivo

**Critério objetivo:** zero citações em `CLAUDE.md`, `HANDOFF.md`, `PLAN.md`, `FILA.md`,
`docs/README.md`, `00-LEIA-ME.md` — e sem execução prevista.

| Origem | Motivo |
|---|---|
| `docs/PLANEJAMENTO/ANALISE-PADROES-DE-TRABALHO-2026-07-03.md` | análise one-off; conclusões já absorvidas |
| `docs/PLANEJAMENTO/ANALISE-PADROES-DE-TRABALHO-2026-07-19.md` | idem |
| `docs/PLANEJAMENTO/PLANO-Otimização para Motores Generativos.md` | "PENDENTE DE EXECUÇÃO" desde 02/07/2026; nunca priorizado |
| `docs/PLANEJAMENTO/PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` | "Pendente de aprovação"; nunca aprovado (29 KB) |
| `docs/PLANEJAMENTO/RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md` | auditoria do plano acima; cai junto (19 KB) |
| `docs/PLANEJAMENTO/REDESIGN-GERAL/` | trabalho **concluído** em 06/07/2026; citado só como "referência" em `PLAN.md` |

---

## O que foi deliberadamente MANTIDO no lugar

Para o próximo agente não tentar "terminar a limpeza" e derrubar coisa viva:

| Documento | Por quê fica |
|---|---|
| `docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md` | FILA item 4 — **em execução** (5/13) |
| `docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/` | material de apoio do item 4 |
| `docs/PLANEJAMENTO/IDEIA-SEQUENCIADOR-DE-PRODUCAO.md` | FILA item 4.4 — função aprovada (`12-FUNCOES` #12) |
| `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/` | FILA item 5 — em espera até ordem do Mestre |
| `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` | FILA item 7 — bloqueado por decisão, tem previsão |
| `docs/PLANEJAMENTO/PLANO-PAINEL-ADMIN.md` | FILA item 9 |
| `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/` | FILA item 4.2 vai refazer a copy e pode precisar |
| `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md` | beta expira 01/09/2026 — data ativa |
| `docs/PLANEJAMENTO/manuais/` | referência técnica consultável |
