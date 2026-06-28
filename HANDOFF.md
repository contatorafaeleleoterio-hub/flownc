# Handoff — FlowNC — 28/06/2026

Status: Planejamento aprovado (análise feita); implementação pendente. Tarefa: responsividade + padronização visual via Design System primeiro.

Feito nesta sessão:
- Diagnóstico dos 3 pontos no contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`:
  1. **4 opções de edição em lote** = segmentado `.seg`/`.segb` (Substituir/Inserir/Renomear/Remover) dentro do `.zone-hd` (linha 1034). Em tela estreita a linha estoura e botões somem — sem media query. Tornar responsivo (wrap/scroll, nunca sumir item).
  2. **Barra lateral** = trilho direito `.drawer-rail` (linha 1288) abas Editor + Importar("Adicionar pasta"); rótulos na VERTICAL (`writing-mode:vertical-rl`, linha 467). Pôr horizontal ou só-ícone; esconder "Editor" quando área de trabalho vazia (manter só Importar).
  3. **Botões Editar/Excluir da lista** = `.btn-edit`/`.btn-del` (linhas 410-419). DS tem só `iconly`/`danger-text`; criar par canônico.

Onde parou: aguardando "pode seguir" para iniciar Etapa 1 (Design System `03-DESIGN-SYSTEM.html`).
Próximo passo: Etapa 1 — adicionar ao DS: (a) componente trilho lateral horizontal + variante só-ícone; (b) par Editar/Excluir da lista. Depois Etapa 2 — aplicar no contrato (segmentado responsivo, trilho horizontal, ocultar Editor sem arquivos, padronizar botões).
Blockers: nenhum.
Arquivos a tocar: `docs/_canonico/03-DESIGN-SYSTEM.html`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.
Retomar com: "continuar"
