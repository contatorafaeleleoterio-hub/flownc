## Why

A tela de Lote carrega quatro informações de estado diferentes ao mesmo tempo — se o programa está marcado, se tem alterações montadas, se já foi executado e se cada alteração está válida. Hoje essas quatro coisas já vivem em lugares separados no código (a fundação do ITEM-13 fechou `status` por alteração e `execucao` por programa), mas não há uma formalização única que garanta que **cada indicador representa uma dimensão só** e que a agregação no nível do programa ("tem avisos?") seja sempre **derivada, nunca armazenada**. Sem isso, os itens de interface 1/3/5/12 correm o risco de reusar um indicador para dois significados (ex.: o ✓ de "tem edição planejada" se confundir com o ✓ de "executado").

O ITEM-11 é **fundação/formalização**: não muda o visual (o próprio plano marca Editor ❌ e os indicadores já existem), apenas trava por teste a separação das quatro dimensões e documenta a matriz ortogonal.

## What Changes

- Formalizar as **4 dimensões ortogonais** de estado do Lote, cada uma com fonte de verdade e indicador próprios:
  1. **Seleção** — `selectedProgramIds` (UI). Indicador: checkbox + highlight.
  2. **Alterações** — derivado de `chips.length` (vazio/possui). Indicador: chips.
  3. **Execução** — `programs[].execucao` (domínio). Indicador: ✓ / spinner (só-visual) / `n de m ✓` (derivado).
  4. **Validação** — `chips[].status` por alteração (domínio). Indicador: ⚠ por alteração.
- **"Possui avisos" no nível do programa** SHALL ser sempre agregação derivada dos `status` das alterações (contagem na hora), nunca um campo armazenado — regra de fonte de verdade única.
- **"Executando"** (spinner) permanece transição só-visual no JS (o `publish` é síncrono no backend); **"parcial"** é derivado de `aplicadas < total`. Nenhum estado novo é criado no backend para isso.
- Testes de **estado (JSON)** provando a ortogonalidade: marcar programa não cria alteração; criar alteração não marca programa; executar não muda seleção; "possui avisos" bate com a contagem dos `status`.
- **Sem mudança visual e sem BREAKING**: nada de render é religado aqui (isso é dos itens 1/3/5/12).

## Capabilities

### New Capabilities
- `dimensoes-estado-lote`: modelo das quatro dimensões ortogonais de estado do Lote (seleção, alterações, execução, validação), onde cada uma vive, qual indicador a representa e a regra de que a agregação por programa é sempre derivada.

### Modified Capabilities
- (nenhuma — o `modelo-estados-alteracao` do ITEM-13 permanece; aqui só se formaliza como ele se combina com seleção e alterações.)

## Impact

- `docs/_canonico/07-ARQUITETURA.md` — adicionar a matriz das 4 dimensões ortogonais por programa/alteração (hoje há a tabela de `status` e a máquina de estados do lote, mas não a matriz).
- `flownc/tests/` — testes de estado (JSON) da ortogonalidade das dimensões e da agregação derivada de avisos.
- `flownc/ui/web_bridge.py` — sem mudança de comportamento; se necessário, apenas comentários apontando cada dimensão à sua fonte.
