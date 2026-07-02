## 1. Design System (03/04)

- [x] 1.1 Adicionar anatomia do `.aviso` no `03-DESIGN-SYSTEM.html` (altura, `.chip-tx`, `.chip-acts`, `.chip-btn`, tooltip 500ms, reduced-motion) + `.rmchip.err`
- [x] 1.2 Atualizar a demo "Estados da alteração" com avisos que exibem ✎/✕, `data-tip` e foco
- [x] 1.3 Corrigir a legenda (avisos agora têm ação inline) e documentar os dois tons
- [x] 1.4 Bump de versão no `04-DESIGN-SYSTEM.md` (v2.7.0) com o resumo do ITEM-03

## 2. Contrato visual (01)

- [x] 2.1 Introduzir helpers `alterStatus/isAviso/avisoCls` e ajustar `chipCls/chipIcon/chipText` para serem status-driven
- [x] 2.2 Adicionar o ramo chip×aviso em `renderFiles` (aviso reusa o bloco de ações do chip)
- [x] 2.3 Adicionar CSS `.aviso` (anatomia herdada) + `.rmchip.err`
- [x] 2.4 Ajustar dados-demo para ilustrar aviso âmbar (`nao_encontrada`) e vermelho (`conflito`)
- [x] 2.5 Garantir que o contrato `01` ficou idêntico à cópia aprovada `SUGESTAO-ITEM-03`

## 3. Backend

- [x] 3.1 Confirmar que o `web_bridge` já entrega `chip.status` (ITEM-13) — sem alteração de core/bridge

## 4. Verificação

- [x] 4.1 `pytest` verde (248) — zero regressão
- [ ] 4.2 Revisão visual app↔contrato nas áreas tocadas (aprovação do Mestre)
