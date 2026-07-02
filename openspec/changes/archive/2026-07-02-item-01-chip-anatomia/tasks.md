## 1. Design System (feito antes do contrato)

- [x] 1.1 Adicionar ao `03-DESIGN-SYSTEM.html` o CSS da anatomia (`.chip` 24px, `.chip-tx`, `.chip-acts`, `.chip-btn`, tooltip `[data-tip]`) + `.chip.applied`.
- [x] 1.2 Atualizar a demo dos chips (ITEM-13) para a anatomia real (ícone + resumo + ✎/✕ + tooltip) e a nota de interação.
- [x] 1.3 Changelog `04-DESIGN-SYSTEM.md` → v2.6.0.

## 2. Contrato oficial `01`

- [x] 2.1 Portar o CSS do chip (idêntico ao DS) para `01-PAINEL-CONTRATO-VISUAL.html`.
- [x] 2.2 Reescrever o markup do chip em `renderFiles` (ícone + `chip-tx` truncado + `chip-acts` com ✎/✕ + `aria-label`/`data-tip`/`onkeydown`).
- [x] 2.3 Adicionar helpers `chipTrunc`, `chipKey`, `delChip`, `editChip`; `chips-cell` vira `role="list"`.
- [x] 2.4 Confirmar que o contrato ficou idêntico à cópia aprovada.

## 3. Verificação

- [x] 3.1 `pytest` verde (backend inalterado — zero regressão sobre os 248).
- [x] 3.2 Revisão visual — **aprovada pelo Mestre** sobre a cópia `SUGESTAO-ITEM-01-chips-alteracao.html` (02/07/2026); contrato ficou idêntico à cópia.
