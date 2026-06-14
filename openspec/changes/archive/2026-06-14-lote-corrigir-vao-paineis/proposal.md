## Why

Na tela Lote do **app**, os dois painéis (Programas, à esquerda; Lote de edições, à direita)
não preenchem a largura disponível: sobra uma **faixa vazia larga no meio**, com a cor de
fundo da tela aparecendo entre eles (ver captura do Mestre, retângulo vermelho). O mockup
`mockups/painel-final.v4.html` — que é o contrato — divide a largura **~50% para cada painel**,
com apenas o respiro de 16px entre os dois. O app está divergindo do contrato.

## What Changes

- Na tela Lote do app, os dois painéis passam a **dividir a largura disponível** (≈50/50),
  preenchendo a linha — sem a faixa vazia central. Fica só o espaçamento de 16px (gutter),
  como no mockup.
- Investigar e remover a causa do vão: algum limite de largura, política de tamanho que não
  expande de fato, ou `stretch`/`addStretch` sobrando no layout da `LoteScreen`.

## Capabilities

### New Capabilities
<!-- nenhuma -->

### Modified Capabilities
<!-- nenhuma — correção visual/layout; não altera requisito de comportamento. -->

## Impact

- `flownc/ui/screens/lote_screen.py` — layout horizontal dos dois painéis (size policy / stretch).
- Possivelmente `flownc/ui/components/program_list_v4.py` (se o widget esquerdo não expande) e
  `flownc/ui/style.qss` (se houver limite de largura no QSS).
- Sem mudança em `core/`. Sem mudança no mockup (já está correto = contrato).
