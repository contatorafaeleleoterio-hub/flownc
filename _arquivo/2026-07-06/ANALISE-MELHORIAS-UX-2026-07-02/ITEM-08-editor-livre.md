# ITEM 08 — Editor com edição totalmente livre (P3)

## 1. Problema / objetivo
Editor de texto pleno (cursor livre, digitar, delete/enter, copiar/colar, seleção múltipla, inserir/remover linhas, undo/redo, numeração, busca). Spec recomenda **CodeMirror 6**. Preservar integrações FlowNC (substituições, biblioteca, localização+contagem, borda CNC) e RNFs (10MB sem travar, encoding/EOL/BOM byte-fiel, indicador "modificado").

## 2. Comportamento atual (arquivo:linha)
- Editor 2D é próprio, baseado em conteúdo `GC[id]` em memória e pilha `undoStack2D` (`01-…html:2221,2344`); salvar via `b.saveEditor` (2440-2448). **CONFIRMADA.**
- Dirty indicado por `edit-dot` na linha e no `#saveBtn` (`02-CONTEXTO §17.2`; `01-…html:2221`). **CONFIRMADA.**
- Gravação byte-fiel + SHA-256 já garantida no core `inplace_save.py`; encoding/EOL/BOM em `07-ARQUITETURA.md:88-91`. **CONFIRMADA (RNF de IO já atendido no core).**
- Realce de sintaxe por famílias de código é decisão firmada (`02-CONTEXTO §13`, editor). **CONFIRMADA (pendente/planejado).**
- Não usa CodeMirror/Monaco hoje. **CONFIRMADA.**

## 3. Componentes envolvidos
Editor 2D (JS do contrato, `GC`/`undoStack2D`/`saveEditor`), paleta de snippets, localização/contagem.

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html` (editor), `web_bridge.py` (`openEditor`/`saveEditor`), `flownc/core/inplace_save.py` (mantém IO), assets (bundle do CodeMirror offline).

## 5. Estados envolvidos
`GC[id]` (buffer), snapshot de abertura (necessário p/ item 9), dirty (`undoStack2D`).

## 6. Impactos
- **Área de Trabalho:** ⚠ chips/edições em lote continuam separados do editor livre; garantir que a "Borda CNC" das substituições use o motor do core, nunca regex ad-hoc (spec).
- **Editor:** ✅ substituição pela adoção de editor de código.
- **Execução:** ❌ direto.

## 7. Dependências
Isolado, mas **9 (Reverter)** depende do snapshot de abertura definido aqui. Maior esforço → P3.

## 8. Riscos / regressão
Trocar o editor próprio por CodeMirror é reescrita de componente: risco de perder dirty-dot, atalhos globais (Ctrl+F/S/G — `02-CONTEXTO §17.2`), vigia de alteração externa (`editor_panel.py`/EC-12). Bundle CM6 precisa ser **offline** (empacotado no EXE). QWebEngine = Chromium recente, compatível.

## 9. Migração / alteração arquitetural
Decisão arquitetural relevante (adotar CodeMirror 6). **Requer aprovação explícita** — é reescrita, não ajuste. Alternativa: evoluir o editor próprio (menor risco, menos recursos). Reordenar como passo condicional atrás de gate do Mestre.

## 10. Melhorias adicionais
Ao adotar CM6, realce de sintaxe (item já firmado) e "Ir para Linha" (Ctrl+G) vêm quase de graça.

## 11. Validar com o Mestre — **DECISÃO ARQUITETURAL**
- Adotar CodeMirror 6 (reescrita do editor, offline no EXE) **ou** evoluir o editor próprio atual? Trade-off custo × recursos.
- Confirmar limite de 10MB e preservação byte-fiel como RNF de aceite.

## ✅ DECISÃO DO MESTRE (02/07/2026)
- **Adotar CodeMirror 6** (gratuito, licença MIT, embutido offline no EXE). A gravação segura do core (`inplace_save.py`) permanece intacta. Entra por último (P3), com testes completos.
