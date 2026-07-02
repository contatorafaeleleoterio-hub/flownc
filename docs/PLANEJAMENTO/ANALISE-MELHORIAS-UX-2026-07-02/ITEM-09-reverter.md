# ITEM 09 — Botão Reverter (voltar ao original) (P3)

## 1. Problema / objetivo
Renomear "Desfazer edições" → **"Reverter"/"Descartar alterações"** (evitar colisão com Ctrl+Z). Habilitado só quando buffer ≠ snapshot de abertura; restaura o **snapshot em memória** (não relê o disco); manter o revert na pilha de undo (Ctrl+Z desfaz o revert) → confirmação leve (popover), não modal bloqueante. Independente do Ctrl+Z.

## 2. Comportamento atual (arquivo:linha)
- No editor há undo local (`undoStack2D`, `01-…html:2344`) e salvar (`saveEditor` 2440). Não há botão "Reverter ao original" explícito no contrato. **HIPÓTESE — confirmar ausência varrendo o bloco do editor 2D (2553+) na Fase 2.**
- `undoLastSave()` na ponte é reservado/não implementado (`07-ARQUITETURA.md:68`) — isso é "desfazer após salvar", conceito próximo mas distinto de reverter buffer ao snapshot. **CONFIRMADA.**
- Não há captura explícita de "snapshot de abertura" isolada do `GC[id]` atual. **HIPÓTESE.**

## 3. Componentes envolvidos
Editor 2D (buffer `GC`, `undoStack2D`, `#saveBtn`), toast/popover DS.

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html` (editor), `web_bridge.py` (`openEditor` deve fornecer/guardar o conteúdo de abertura).

## 5. Estados envolvidos
`snapshotAbertura[id]` (novo, bytes originais em memória na abertura), `GC[id]` (buffer atual). Reverter: `GC[id] = snapshot`, empilhar no undo.

## 6. Impactos
- **Área de Trabalho:** ❌.
- **Editor:** ✅ botão Reverter ao lado de Salvar, estilo secundário, disabled quando limpo.
- **Execução:** ❌.

## 7. Dependências
Depende de **8** (definição do snapshot de abertura e do modelo do editor). Vem por último.

## 8. Riscos / regressão
Se relesse o disco (em vez do snapshot em memória), arquivo alterado externamente corromperia o revert — usar snapshot em memória (spec + vigia EC-12). Confirmação leve para não virar modal bloqueante.

## 9. Migração / alteração arquitetural
Capturar snapshot na abertura (`openEditor`). Pequena, mas depende de como o item 8 estruturar o buffer.

## 10. Melhorias adicionais
Rótulo alinhado ao princípio "nome do botão = efeito" (§10). Preferir "Reverter" (curto, claro).

## 11. Validar com o Mestre
- Rótulo final: "Reverter" vs "Descartar alterações"?
- Confirmação leve (popover) em vez de modal — ok?
