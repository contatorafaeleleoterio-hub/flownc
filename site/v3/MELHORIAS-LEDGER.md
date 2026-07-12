# Ledger de melhorias — Página de vendas (site/v3/)

Registro de cada rodada do pipeline de auto-melhoria (`docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/19-PIPELINE-AUTOMELHORIA.md`).
O agente lê este arquivo ANTES de cada rodada (não repetir, não desfazer) e escreve uma linha DEPOIS.

**Como preencher cada linha:** número · data · melhoria aplicada · item da rubrica que atacou · arquivos tocados · resultado (aplicada/revertida) · commit.

| # | Data | Melhoria | Item da rubrica | Arquivos | Resultado | Commit |
|---|------|----------|-----------------|----------|-----------|--------|
| 0 | 2026-07-10 | Baseline — página única `index.html` composta no arco D1→D7 com a copy ⭐ aprovada; camada CSS/JS reusada. Imagens ainda em placeholder. | — | site/v3/index.html, sections.css | baseline | (sem commit) |
| 1 | 2026-07-10 | Acessibilidade: `aria-hidden="true"` em 10 SVGs decorativos inline (ícones de check, cadeado, chevrons de accordion, botão fechar da demo). Impede leitores de tela de anunciar dados de path sem sentido. | 3 — Acessibilidade | site/v3/index.html | aplicada | (branch refino-melhorias) |
| 2 | 2026-07-12 | Hero conforme a regra do `11` (beat 1): placeholder de tela de sistema (`SOL-01`) removido; imagem real `cena1-hero-maquina-espera` ligada como fundo em tela cheia (novo `.hero--scene`: overlay lateral p/ contraste, `--img-filter`, coluna única, `min-height 86vh`). `srcset` com descritores `w` + `width/height` + `fetchpriority=high` (LCP: desktop usa @2x, verificado no Chrome). Verificado: sem imagem quebrada, form de leads íntegro, variantes a/b/c/d intocadas (modificador novo). | 5 — Storytelling (hero sem sistema) | site/v3/index.html, site/v3/assets/css/sections.css | aplicada | (branch refino-melhorias) |
| 3 | 2026-07-12 | Marca oficial no header (pedido do Mestre, paridade com o site no ar): `logo_flownc.png` copiada pra v3 + badge `Beta v4.0` + header escuro (`.site-header--dark`, mesmo rgba do site online). Wordmark de texto substituída só no header; fechamento/rodapé seguem texto. Verificado no Chrome (hard reload). | 1 — Fidelidade à marca | site/v3/index.html, components.css, assets/img/logo_flownc.png | aplicada | (branch refino-melhorias) |

---

## Pendências conhecidas nesta baseline (candidatos das próximas rodadas)
- ~~Hero ainda usa placeholder de imagem de **sistema** (`SOL-01`)~~ — resolvido na rodada 2.
- Placeholders de imagem com nomes antigos nos pilares da Revelação (D5): mapa do `11` manda `hero-lote-completo` (pilar 1) + `solucao-relatorio-auditoria` (pilar 2) — telas reais existem em `site/v2/assets/img/`, faltam copiar pra v3 e ligar. **Próximo candidato.**
- Cenas 2, 3 e 7 (dor/custo/fechamento) já geradas em `site/v3/assets/img/` e ainda não ligadas às seções.
- Verificação mobile real pendente (Mestre verifica; desktop verificado na rodada 2).
- Hero @2x é 1024px — em telas largas DPR-1 fica upscale; se notar moleza, gerar variante maior via pipeline 18.
