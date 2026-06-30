# Handoff — FlowNC — 29/06/2026

Status: **Sessão de mapeamento/planejamento concluída.** Refactor do painel mapeado em 9 itens com planos isolados. Nada de código alterado.

Feito (esta sessão):
- **Diagnóstico de performance (lentidão geral):** causa raiz não é a tecnologia — é o código. (1) Editor desenha o arquivo inteiro de uma vez + ouvinte de clique por código/linha, sem virtualização (`renderEditor2D`, contrato ~2489); (2) cada clique relê todos os arquivos do disco (`_rebuild_derived`/`_scan_lote`, `web_bridge.py`), sem cache; (3) lista redesenhada inteira. **Veredito: manter QWebEngine.** Solução: **CodeMirror 6** (MIT, gratuito, offline) no editor + cache no Python + lista virtualizada + medir antes/depois.
- **Clarificações do Mestre:** item 6.3 = **seletor de comando** (Fanuc/Siemens/Haas/Mazak) ligado ao perfil de máquina (define códigos/regras/significado). Item 5 (UX) decidido: disquete=salvar (acende laranja com conteúdo), marcador=abrir modelos via popover.
- **Documentação criada** em `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/`: `00-INDICE-E-ANALISE.md` (análise + mapa dos 9 itens + decisões + orientações p/ próximo agente) e `ITEM-01..09-*.md` (plano isolado por item).
- **Processo decidido:** modelo híbrido (índice central + 1 arquivo por item), trabalhar um item por vez.

Onde parou: planejamento documentado; nenhum item de execução iniciado.

Próximo passo: detalhar e executar o **ITEM-01 (performance)** — começar medindo o baseline. Ordem sugerida: 1→2→3→4→5→6→7→8→9.

Blockers: nenhum. Vários itens têm pontos "confirmar com o Mestre" (marcados nos planos) a resolver no início de cada execução.

Arquivos-chave: `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/00-INDICE-E-ANALISE.md`, `flownc/ui/web_bridge.py`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.

Retomar com: "continuar".
