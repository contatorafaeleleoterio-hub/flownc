## Context

Atualmente, `lote_screen.py` exibe um botão global "Aplicar aos marcados" na barra de ferramentas da área de trabalho do lote. Esse botão só é habilitado sob condições específicas (algum programa marcado e alguma edição vazia) e seu comportamento não é óbvio.

Além disso, edições órfãs (sem programas associados) exibem apenas uma mensagem estática no `_EdicaoCard` orientando o usuário a adicionar programas ou remover a edição, o que exige que o usuário use os controles no topo do card ou navegue pela interface.

## Goals / Non-Goals

**Goals:**
- Simplificar a interface eliminando o botão global "Aplicar aos marcados".
- Fornecer ações diretas no próprio local do problema (inline no card da edição órfã) para atribuir os programas marcados ou excluir a edição.

**Non-Goals:**
- Alterar o modelo de dados de `Edicao` ou outras regras de validação no núcleo (`core/`).
- Alterar o comportamento de cartões com programas válidos ou com outros conflitos.

## Decisions

### 1. Remoção do Botão Global
Removeremos completamente `self._btn_aplicar` da interface do lote. A lógica associada (`_on_aplicar_marcados` e `_refresh_aplicar`) será removida, uma vez que a atribuição de programas será feita de forma direcionada.

### 2. Sinais e Botões Inline no `_EdicaoCard`
Quando o card estiver no estado `sem_prog`, o aviso estático será substituído por um widget contendo a mensagem e dois botões:
- **Atribuir marcados**: Disparará um novo sinal `atribuir_marcados = Signal()` no `_EdicaoCard`.
- **Remover edição**: Conectará seu clique diretamente ao sinal `excluir` já existente do card.

No `lote_screen.py`, conectaremos o sinal `atribuir_marcados` a um novo método `self._on_atribuir_marcados(idx)`, que receberá os arquivos marcados e atualizará a edição de índice correspondente.

## Risks / Trade-offs

- **[Risk]** Usuário clicar em "Atribuir marcados" por engano. → **Mitigação**: O acordeão de programas do cartão permite reverter ou remover programas específicos a qualquer momento antes da execução.
