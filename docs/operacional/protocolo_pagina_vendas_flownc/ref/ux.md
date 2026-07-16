# ref/ux.md — UX / layout / responsivo / form / performance (FlowNC)

Bullets imperativos. Objetivo único da página guia toda decisão visual.
Tokens visuais (cor, fonte, espaçamento) vêm de `docs/marketing/02-DS-PAGINA.md` — este arquivo
não redefine visual, aponta para o contrato.

## Hierarquia
- 1 mensagem dominante por dobra; olho vê headline → depois CTA.
- Tipografia ≥16px corpo; headlines grandes; negrito só no crítico.
- Blocos/cards com ícone para benefícios e problemas; muito espaço em branco.
- Escaneável: títulos claros, listas, sem parágrafos densos.

## CTA / conversão
- Attention ratio 1:1 — 1 ação-alvo, remover links concorrentes.
- CTA repetido: hero + meio + final; sticky no mobile.
- Alto contraste no botão; texto claro; área de toque grande.

## Responsivo (não existe mobile separado)
- Desktop e mobile são a **mesma página responsiva** — não existe `mobile.html` com conteúdo
  próprio para editar (é só redirect). Testar visual em largura mobile e desktop no mesmo `index.html`.
- Menu mínimo (logo + CTA); hambúrguer enxuto.
- Campos e botões grandes; carrosséis responsivos.

## Comprimento
- Ticket baixo, mas página pode ser longa: comprimento ditado pela desconfiança da persona
  (SmartScreen, segurança do arquivo), não pelo preço — ver `PROTOCOLO.md` FASE 2.
- Nunca cortar informação essencial à decisão; nunca encher.

## Formulário (gate de e-mail)
- Exatamente **1 campo** (e-mail) antes do download — não "idealmente <5 campos".
- Validação inline; microcopy de risco-zero + link para `privacidade.html`.
- Feedback claro pós-envio (link de download chega por e-mail).

## Performance / acessibilidade
- Página estática publicada no Cloudflare Pages a partir de `docs/site/`.
- Imagens otimizadas conforme `docs/marketing/03-SPEC-IMAGENS.md`.
- Contraste legível; texto sobre imagem com overlay.
- Sticky CTA no mobile mantido; attention ratio 1:1 (única macroconversão = download).
