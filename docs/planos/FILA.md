# FILA — ordem de prioridade dos planos

> **Fonte da verdade da ordem.** Número = prioridade (1 = próximo a executar). Ler este arquivo no início da sessão, pegar o item 1 que estiver 🟢 e continuar dele. Regras em `README.md`.
>
> Status: 🟢 pronto · ⏸️ bloqueado (motivo) · ▶️ em execução · ✅ concluído (mover pra `executados/`).
>
> Ordem confirmada pelo Mestre em 2026-07-15 (animação → página de vendas no topo).
>
> 2026-07-20: Mestre colocou a **Hierarquia de propósito** em 1º (executar já). A animação-demo, já concluída, virou `1.1` para não renumerar o resto da fila.

## Fila

| # | Plano | Status | Onde está hoje |
|---|---|---|---|
| 1 | **Hierarquia de propósito (documentação canônica)** — registrar o propósito de origem do FlowNC (preparar a sequência / ordem das ferramentas) como abordagem disponível para copy e posicionamento futuros. Não é regra e não altera copy existente. | 🟢 pronto | `docs/planos/PLANO-HIERARQUIA-PROPOSITO-E-SECAO-OPERADOR.md` |
| 1.1 | ~~**Animação-demo da página de vendas** — plugar a demo no modal "Ver a demo" do `d.html`~~ | ✅ concluída | `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md` |
| 2 | **Página de vendas** — refatoração (etapas restantes) + decisões de copy (`REFINAMENTO-AUDITORIA-COPY.md` + destino do `d.html`) | ▶️ em execução | `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/00-PLANO-EXECUCAO.md` · `docs/marketing/REFINAMENTO-AUDITORIA-COPY.md` |
| 3 | ~~**Explorer Rodada 3** — correções da maquete do próximo painel (8 etapas, todas feitas; rodada 4 idem)~~ | ✅ concluída | `docs/experimento-explorer/Painel_interativo_explorer/PLANO-EXECUCAO-MOCKUP-RODADA-3.md` |
| 3.1 | **MVP Painel Explorer Otimizado** — plano ÚNICO vivo da frente Explorer (15 etapas + regras de interação da crítica de 25/07); rodadas 2/3 carimbadas como superadas | 🟢 pronto p/ refinar | `docs/experimento-explorer/Painel_interativo_explorer/05-PLANO-DE-EXECUCAO-MVP.md` |
| 4 | **Correções do painel** — backlog da auditoria (tarefas 1–11 e 14) | ⏸️ bloqueado (depende das decisões de copy do item 2) | `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` |
| 5 | **Captura de e-mail** — pendências Resend/teste celular | ⏸️ bloqueado (decisão do Mestre) | `docs/PLANEJAMENTO/PLANO-CAPTURA-EMAIL.md` |
| 6 | **Verificação da refatoração** — decidir se roda ou arquiva | ⏸️ bloqueado (decisão do Mestre) | `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` |
| 7 | **Monetização / licença** — mecanismo de cobrança (`license_engine` não existe) | ⏸️ futuro | `docs/monetizacao/` · `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md` |
| 8 | **Painel Admin** — v2 | ⏸️ futuro | `docs/PLANEJAMENTO/PLANO-PAINEL-ADMIN.md` |

## Concluídos recentes (referência)

- ~~Change OpenSpec `chip-vs-aviso`~~ ✅ 2026-07-15 (arquivada em `openspec/changes/archive/`).
- ~~Refino do backlog do painel (disambiguate→atomize→resilience→validate)~~ ✅ 2026-07-14.
- ~~Desempenho: fim do travamento com muitos programas~~ ✅ 2026-07-14.
