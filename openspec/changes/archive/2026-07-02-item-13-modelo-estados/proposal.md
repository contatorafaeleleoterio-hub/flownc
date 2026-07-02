## Why

Hoje cada alteração do lote só carrega um sinal binário `conflict:bool` (`web_bridge.py:789,809`) — insuficiente para representar as situações reais de uma alteração (montada, aplicada, código ausente, conflito, sem programa). Sem um `status` padronizado e sem um resultado de execução por programa, os itens de interface 1/3/5/12 não têm de onde derivar o que mostrar. O ITEM-13 é a **fundação**: define o modelo único de 5 situações que todos os demais itens leem.

## What Changes

- Introduzir o enum de **5 situações** por alteração: `pendente`, `aplicada`, `nao_encontrada`, `conflito`, `orfa` (decisão do Mestre 02/07/2026).
- Cada chip do estado da ponte passa a carregar `status` (uma das 5) em vez de só `conflict:bool`. `conflict`/`conflictMsg` são derivados de `status` para retrocompatibilidade do render atual.
- Introduzir **resultado de execução por programa** (`execucao: {aplicadas, total, quando} | null`) preenchido por `runCheck`/`publish`.
- Derivar avisos (não armazenar): `nao_encontrada`/`conflito`/`orfa` viram o componente visual `aviso` (já no DS `03/04` e no contrato `01`); `pendente`/`aplicada` continuam chip.
- Testes de serialização da ponte e de mapeamento das 5 situações (fundação com regressão travada).
- **Sem BREAKING para o usuário**: o render atual continua funcionando lendo `conflict` derivado enquanto os itens 1/3/5 migram para `status`.

## Capabilities

### New Capabilities
- `modelo-estados-alteracao`: modelo conceitual único das 5 situações de uma alteração (`pendente/aplicada/nao_encontrada/conflito/orfa`), como cada uma é derivada dos dados (scan, plano, execução) e qual o resultado de execução por programa. É a fonte de verdade de render para os itens 1, 3, 5 e 12.

### Modified Capabilities
- (nenhuma — nenhum spec existente muda requisito; o consumo visual será migrado nos itens 1/3/5.)

## Impact

- `flownc/ui/web_bridge.py` — schema do estado JSON: `status` por chip + `execucao` por programa; derivação de `conflict` a partir de `status`.
- `flownc/core/` — tipo/enum de situação da alteração (alinhar com `Severity` existente e a tabela de `07-ARQUITETURA.md:103-109`).
- `docs/_canonico/07-ARQUITETURA.md` — atualizar a tabela do estado JSON e a de "Estados da alteração".
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — componente `aviso` já sincronizado; consumo por status virá nos itens 1/3/5.
- `flownc/tests/` — testes de serialização e de mapeamento das 5 situações.
