# Plano — VIDEO-01 v3: cartela de abertura com slogan + barra de 3s + ajuste fino de ritmo

Data: 2026-07-19 · Status: **✅ APROVADO pelo Mestre (2026-07-19)** — VIDEO-01 pronto; falta só
o embed na LP v4 (Seção 2 + teaser do Topo), etapa separada com ordem do Mestre.

## Contexto

O V2 (`PLANO-VIDEO01-V2.md`) foi implementado e o Mestre pediu uma rodada final, pequena:
1. **Cartela de abertura:** só o **slogan oficial** (decisão vinculante `08-DECISOES.md` `#17`):
   `Edição de múltiplos programas, sem medo de errar.` — kicker "EDITOR CNC" permanece; as 2
   linhas de copy anteriores saíram. Duração fixa **3,0s** com **barra de carregamento** azul
   na base (esquerda→direita em 3s, espessura de 1 barra da marca de velocidade da logo ≈8px
   na escala exibida).
2. **Ritmo geral:** estava "levemente rápido" → ajuste fino `SPEED 0.5 → 0.6` (cartelas usam
   `holdReal`, tempo real, fora do SPEED).

Sem mudança em `flownc/` nem no contrato canônico → sem bump de versão.

## O que foi feito

1. ~~`auto-player.js` Cena 1: slogan + `holdReal(3000)` + `.progress-track/.progress-fill`
   (animação CSS `cardLoad` 3s linear, tempo real)~~ ✅
2. ~~`auto-player.js` linha 19: `SPEED = 0.6`~~ ✅
3. ~~Regravação (`gravar.py`): gate OK — 30 programas, 0 avisos; bruto 46,8s~~ ✅
4. ~~`gerar_final.ps1`: teaser re-tunado (`$teaserStart 11.5→14.4`, `$teaserDur 9→10.8`,
   `$posterAt 18.5→22.8`) + encode: MP4 4,88MB · WebM 3,92MB · teaser 0,34MB · 2 posters~~ ✅
5. ~~Slogan registrado: `08-DECISOES.md` `#17` (supera a tagline de 15/07) +
   `01-COPY-PAGINA.md` §0~~ ✅
6. ~~Higiene: V2 marcado como implementado (Revisão 1 dele migrou pra cá); LEIA-ME atualizado~~ ✅

## Verificação feita

- Gate do `gravar.py`: 30 · 0 avisos ✔
- Frames conferidos: poster principal (22,8s) mostra a lista com chips variados e rodapé
  "30 · 66 alterações" ✔; janela do teaser começa no pós-WOW e cobre a cena 4b ✔
- Pesos dentro do orçamento (≤8MB / ≤1,5MB) ✔
- Pendente: **revisão visual do Mestre** (cartela nova + ritmo) — gate final.
