# FILA — ordem de prioridade dos planos

> **Fonte da verdade da ordem.** Número = prioridade (1 = próximo a executar). Ler este arquivo no início da sessão, pegar o item 1 que estiver 🟢 e continuar dele. Regras em `README.md`.
>
> Status: 🟢 pronto · ⏸️ bloqueado (motivo) · ▶️ em execução · ✅ concluído (mover pra `executados/`) · ⛔ off, sem previsão (arquivado — não abrir).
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
> **2026-08-04: sessão de descoberta com o Mestre derrubou 8 premissas dos canônicos.** A revisão documental
> foi executada na hora (item **4.1**, concluído) e abriu três frentes novas: **4.2** copy refeita, **4.3** lacunas
> de UI no contrato visual, **4.4** montagem de sequência. Entraram como sufixos do item 4 (precedente do `1.1`)
> para não renumerar a fila. **Ler `docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` antes de pegar qualquer um deles.**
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
| 4.1 | ~~**Revisão documental pós-descoberta (04/08/2026)** — a sessão de descoberta com o Mestre derrubou 8 premissas dos canônicos. Criado o `14-ROTINA-REAL-DO-OPERADOR.md`, refundado o `13` (5 dores), corrigidos `02`, `12`, `06`, `07`, `08`, `09`, `05`, `00`, doc de treinamento de agentes, capacidades da descoberta isolada, `HANDOFF`, `LESSONS`, sequenciador e specs OpenSpec.~~ | ✅ concluída | `C:\Users\USUARIO\.claude\plans\de-acordo-com-o-curried-gosling.md` |
| 4.2 | **Copy e marketing refeitos a partir dos canônicos novos** — toda a copy no ar deriva de premissas derrubadas (Dor 3 "lista cega" negada, "fora do turno", "abrir arquivo por arquivo", lote de 30 programas). Escopo: `docs/marketing/` (`01-COPY-PAGINA`, `05-BANCO-DE-COPY`), `docs/site/`, protocolo de página de vendas (`ref/flownc.md` responde "cite Fanuc" — errado por `08` `#19`). **Ordem do Mestre: refazer, não remendar.** | 🟢 pronto | `docs/marketing/` · `docs/operacional/protocolo_pagina_vendas_flownc/` |
| 4.3 | **Lacunas de UI abertas pela descoberta** — mexer no contrato visual exige cópia + aprovação e sobe versão do app, por isso ficou fora da rodada documental. Itens: (a) `M198` ausente na biblioteca de códigos do contrato (só existe `M98` como snippet solto); (b) dialetos entregues como "1 ativo + 3 em breve", oposto do requisito de agnosticismo (`08` `#19`); (c) Verificador em Lote marcado "Em breve" no contrato enquanto `12` o declara 2ª prioridade — contradição tripla com `09`; (d) localizar ocorrência em nível de lote e lista ordenável não existem no mapa de elementos (`05`). | 🟢 pronto | `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` · `05-MAPA-ELEMENTOS.md` |
| 4.4 | **Montagem de sequência (função #12)** — gerar o programa de chamada de subprogramas que hoje o operador digita à mão no painel. Função **aprovada, não implementada**. Antes da proposta OpenSpec: pesquisa nos manuais (chamada por comando; `M198` × `M98`) e mockup primeiro. | ⏸️ aguarda priorização do Mestre | `docs/PLANEJAMENTO/IDEIA-SEQUENCIADOR-DE-PRODUCAO.md` · `12-FUNCOES-DO-SISTEMA.md` #12 |
| 5 | **Correções do painel** — backlog da auditoria. Pendências verificadas 2026-07-28 e **em espera até segunda ordem do Mestre**. | ⏸️ em espera (segunda ordem) | `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/PENDENCIAS-EM-ESPERA.md` |
| 6 | **Captura de e-mail + download** — blocos 1-4 (download instantâneo, e-mail loga erro, copy) CONCLUÍDOS e validados pelo Mestre em 2026-07-29. Falta só o domínio no Resend (SPF/DKIM/DMARC) — plano de execução via API escrito, aguardando revisão + credenciais do Mestre. | ⏸️ falta revisão do plano de API + credenciais do Mestre | `PLANO-conserto-pagina-vendas-email-download.md` (blocos 1-4 ok) · `PLANO-verificacao-dominio-resend-dns-api.md` (raiz, blocos 5-7, não revisado) |
| 7 | **Verificação da refatoração** — decidir se roda ou arquiva | ⏸️ bloqueado (decisão do Mestre) | `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` |
| 8 | ~~**Monetização / licença**~~ — **frente DESATIVADA em 04/08/2026 por ordem do Mestre, sem previsão de retomada.** O debate multiagente (Protocolo PDAA) foi encerrado no meio (fase 3b) e toda a pasta saiu do caminho de leitura. **Não abrir, não citar, não retomar sem ordem explícita.** Se voltar um dia, começa pelo manifesto — a fase 3a do debate foi decidida sobre uma premissa que caiu na descoberta de 04/08. | ⛔ off, sem previsão | `docs/_arquivo/2026-08-04-sem-previsao/MANIFESTO.md` |
| 9 | **Painel Admin** — v2 | ⏸️ futuro | `docs/PLANEJAMENTO/PLANO-PAINEL-ADMIN.md` |

## Concluídos recentes (referência)

- ~~Change OpenSpec `chip-vs-aviso`~~ ✅ 2026-07-15 (arquivada em `openspec/changes/archive/`).
- ~~Refino do backlog do painel (disambiguate→atomize→resilience→validate)~~ ✅ 2026-07-14.
- ~~Desempenho: fim do travamento com muitos programas~~ ✅ 2026-07-14.
