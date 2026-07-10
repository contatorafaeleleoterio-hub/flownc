# Ledger de melhorias — Página de vendas (site/v3/)

Registro de cada rodada do pipeline de auto-melhoria (`docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/19-PIPELINE-AUTOMELHORIA.md`).
O agente lê este arquivo ANTES de cada rodada (não repetir, não desfazer) e escreve uma linha DEPOIS.

**Como preencher cada linha:** número · data · melhoria aplicada · item da rubrica que atacou · arquivos tocados · resultado (aplicada/revertida) · commit.

| # | Data | Melhoria | Item da rubrica | Arquivos | Resultado | Commit |
|---|------|----------|-----------------|----------|-----------|--------|
| 0 | 2026-07-10 | Baseline — página única `index.html` composta no arco D1→D7 com a copy ⭐ aprovada; camada CSS/JS reusada. Imagens ainda em placeholder. | — | site/v3/index.html, sections.css | baseline | (sem commit) |
| 1 | 2026-07-10 | Acessibilidade: `aria-hidden="true"` em 10 SVGs decorativos inline (ícones de check, cadeado, chevrons de accordion, botão fechar da demo). Impede leitores de tela de anunciar dados de path sem sentido. | 3 — Acessibilidade | site/v3/index.html | aplicada | (branch refino-melhorias) |

---

## Pendências conhecidas nesta baseline (candidatos das próximas rodadas)
- Hero ainda usa placeholder de imagem de **sistema** (`SOL-01`) — deveria ser atmosfera de usinagem (regra do storytelling). **Alta prioridade.**
- Placeholders de imagem com nomes antigos da página descartada.
- Página nunca aberta em navegador — falta verificação visual real (layout/mobile).
- Imagens reais (atmosfera + telas) ainda não ligadas.
