# Handoff — FlowNC — 2026-07-12 (Sessão: Pipeline 19 rodadas 2–3 na página v3)

Status: frente REFATORACAO-PAGINA-VENDAS ativa — `site/v3/` em refino via pipeline 19. (Frente EXPERIMENTO-EXPLORER pausada: mockup rodada 2 concluído, aguarda validação do Mestre.)

Feito nesta sessão:
- **Rodada 2 do pipeline 19** (`site/v3/`, modo teste, branch `refino-melhorias`): hero conforme regra do `11` — placeholder de tela de sistema removido; foto real `cena1-hero-maquina-espera` como fundo tela cheia escurecido (`.hero--scene`), `srcset` c/ descritores `w` + `fetchpriority` (LCP). Verificado no Chrome desktop; mobile fica com o Mestre. Commit `8db86ba`.
- **Rodada 3 (pedido do Mestre):** marca oficial no header da v3 — `logo_flownc.png` + badge `Beta v4.0` + header escuro, paridade com o site no ar. Commit `da377e9`. Ledger `site/v3/MELHORIAS-LEDGER.md` atualizado (rodadas + pendências).

Onde parou: v3 com hero e header prontos; pilares da Revelação (D5) ainda com placeholders.
Próximo passo: **decisão do Mestre sobre a reorganização da pasta `site/` e dos docs de copy** (proposta apresentada no fim desta sessão: produção/em-refino/versões + doc de copy por seção com racional). Depois: ligar `hero-lote-completo` + `solucao-relatorio-auditoria` nos pilares D5 (próxima rodada do pipeline 19).
Blockers: nenhum. Atenção: deploy Cloudflare publica da raiz `site/` na master — reorganização não pode mover os arquivos da raiz.
Arquivos tocados: `site/v3/index.html`, `site/v3/assets/css/sections.css`, `site/v3/assets/css/components.css`, `site/v3/assets/img/logo_flownc.png`, `site/v3/MELHORIAS-LEDGER.md`, `HANDOFF.md`.

Frente paralela — EXPERIMENTO-EXPLORER: retomar com "continuar" (ver `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-2.md`).

Retomar com: "continuar"
