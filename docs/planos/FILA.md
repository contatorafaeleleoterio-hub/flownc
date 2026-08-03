# FILA — ordem de prioridade dos planos

> **Fonte da verdade da ordem.** Número = prioridade (1 = próximo a executar). Ler este arquivo no início da sessão, pegar o item 1 que estiver 🟢 e continuar dele. Regras em `README.md`.
>
> Status: 🟢 pronto · ⏸️ bloqueado (motivo) · ▶️ em execução · ✅ concluído (mover pra `executados/`).
>
> Ordem confirmada pelo Mestre em 2026-07-15 (animação → página de vendas no topo).
>
> 2026-07-20: Mestre colocou a **Hierarquia de propósito** em 1º (executar já). A animação-demo, já concluída, virou `1.1` para não renumerar o resto da fila.
>
> 2026-07-29: item 5 (captura de e-mail + download) auditado e fechado — é o próximo a pegar (item 4 segue em espera). Ícone corrigido pra 🟢 (estava `▶️`, que na legenda é "em execução").
>
> 2026-07-31: entrou o plano de **desempenho com pasta grande** (sintoma trazido pelo Mestre: 2.000+ arquivos
> travam o app baixado). Aprovado e já em execução → assumiu o nº 4 e os antigos 4-8 desceram um lugar
> (reorganização explícita, não renumeração silenciosa).
>
> 2026-07-29 (noite): blocos 1-4 do item 5 (código: e-mail loga erro, download instantâneo, copy sincronizada) CONCLUÍDOS e validados pelo Mestre em navegador (D2-D5 ok). Falta só a Parte A (domínio no Resend + DNS) — plano de execução via API escrito em `PLANO-verificacao-dominio-resend-dns-api.md` (raiz), ainda **não revisado nem executado**. Precisa de 2 credenciais do Mestre (Resend API Key + Cloudflare API Token) antes de rodar.

## Fila

| # | Plano | Status | Onde está hoje |
|---|---|---|---|
| 1 | ~~**Hierarquia de propósito (documentação canônica)** — registrar o propósito de origem do FlowNC (preparar a sequência / ordem das ferramentas) como abordagem disponível para copy e posicionamento futuros. Não é regra e não altera copy existente.~~ | ✅ concluída | `docs/planos/PLANO-HIERARQUIA-PROPOSITO-E-SECAO-OPERADOR.md` |
| 1.1 | ~~**Animação-demo da página de vendas** — plugar a demo no modal "Ver a demo" do `d.html`~~ | ✅ concluída | `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md` |
| 2 | ~~**Página de vendas** — refatoração + decisões de copy. Encerrado pelo Mestre (2026-07-28): a página **aprovada e no ar** é a versão final; a sandbox `docs/site/v3/` é material antigo, descartado.~~ | ✅ concluída | `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/00-PLANO-EXECUCAO.md` |
| 3 | ~~**Explorer Rodada 3** — correções da maquete do próximo painel (8 etapas, todas feitas; rodada 4 idem)~~ | ✅ concluída | `docs/experimento-explorer/Painel_interativo_explorer/PLANO-EXECUCAO-MOCKUP-RODADA-3.md` |
| 4 | **Desempenho com pasta grande (2.000+ programas)** — remover a gaveta de importação (usar o seletor nativo do Windows), monitor enxuto, listas virtualizadas, cortes de código morto. Etapas 1 a 5 de 13 concluídas; próxima é a 6 (lista virtualizada), com cópia+aprovação do contrato antes do oficial. | ▶️ em execução (5/13) | `docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md` |
| 5 | **Correções do painel** — backlog da auditoria. Pendências verificadas 2026-07-28 e **em espera até segunda ordem do Mestre**. | ⏸️ em espera (segunda ordem) | `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/PENDENCIAS-EM-ESPERA.md` |
| 6 | **Captura de e-mail + download** — blocos 1-4 (download instantâneo, e-mail loga erro, copy) CONCLUÍDOS e validados pelo Mestre em 2026-07-29. Falta só o domínio no Resend (SPF/DKIM/DMARC) — plano de execução via API escrito, aguardando revisão + credenciais do Mestre. | ⏸️ falta revisão do plano de API + credenciais do Mestre | `PLANO-conserto-pagina-vendas-email-download.md` (blocos 1-4 ok) · `PLANO-verificacao-dominio-resend-dns-api.md` (raiz, blocos 5-7, não revisado) |
| 7 | **Verificação da refatoração** — decidir se roda ou arquiva | ⏸️ bloqueado (decisão do Mestre) | `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` |
| 8 | **Monetização / licença** — mecanismo de cobrança (`license_engine` não existe) | ⏸️ futuro | `docs/monetizacao/` · `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md` |
| 9 | **Painel Admin** — v2 | ⏸️ futuro | `docs/PLANEJAMENTO/PLANO-PAINEL-ADMIN.md` |

## Concluídos recentes (referência)

- ~~Change OpenSpec `chip-vs-aviso`~~ ✅ 2026-07-15 (arquivada em `openspec/changes/archive/`).
- ~~Refino do backlog do painel (disambiguate→atomize→resilience→validate)~~ ✅ 2026-07-14.
- ~~Desempenho: fim do travamento com muitos programas~~ ✅ 2026-07-14.
