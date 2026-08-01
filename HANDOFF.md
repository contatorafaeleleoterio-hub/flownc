# Handoff — FlowNC — 2026-08-01

Status: plano de desempenho "pasta grande" em execução — etapas 1.1 a 5 de 13 concluídas e reportadas.
Feito nesta sessão:
- Etapa 1.1: bancada estendida (10 cenários novos: `runCheck`/`publish`, multi-edição E=1..10, arquivo grande, `--startup`, RSS, `JSON.parse`); baseline em `_sessao/bench/antes-completo.json`; achados em `_sessao/AUDITORIA-DESEMPENHO.md` (destaque: `publish()` é o gargalo maior, não `createEdit`).
- Etapa 2+3 `[CRÍTICO]`: gaveta de importação removida (backend + contrato); `addPrograms()`/`reimportLastFolder()` no lugar. Gate manual (QA real via QWebEngine) passou, zero erro de console.
- Etapa 4: `addPrograms` com pasta inicial lembrada, leitura de metadados em lote, thread acima de 300 arquivos (overlay `loadingFolder`).
- Etapa 5 `[CRÍTICO]`: `core/folder_monitor.py` reescrito — só vigia os arquivos da área (não a pasta inteira), 5s/30s por foco; `core/cnc_files.py` novo (unifica as 3 cópias de extensão CNC). Gate manual: edição+remoção externa detectada em 0,2s.
- **Falha de processo corrigida:** etapas 2/3/5 editaram `01-PAINEL-CONTRATO-VISUAL.html` direto, pulando cópia+aprovação do `PROTOCOLO-DE-MELHORIAS.md §3A`. Corrigido retroativo — ver `LESSONS.md` 2026-08-01.

Onde parou: etapa 5 concluída; a pedido do Mestre, entreguei documento de decisões em vez de seguir para a etapa 6.
Próximo passo (regra obrigatória a partir de agora — NÃO editar `01-PAINEL-CONTRATO-VISUAL.html` direto):
1. A cópia de trabalho da etapa 6 **já existe**: `docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/SUGESTAO-ETAPA-06-LISTA-VIRTUALIZADA.html` (cópia fiel do contrato atual, sem a gaveta). Continuar a implementar a etapa 6 **nela**, nunca no `01` oficial.
2. Mostrar a cópia editada ao Mestre e esperar aprovação explícita ("sim").
3. Só depois do "sim": aplicar a mesma mudança em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, e então em `flownc/ui/web_bridge.py`/`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (JS) conforme `07-ARQUITETURA.md`.
Cada etapa seguinte (6b, 7, 13...) que tocar o contrato repete esse ciclo: nova cópia (ou reaproveitar a mesma pasta) → aprovação → oficial. Ver `LESSONS.md` 2026-08-01 e `docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/DECISOES-DA-SESSAO.md` pro contexto de por que essa regra virou obrigatória.
Blockers: nenhum.
Arquivos tocados: `tools/bench_pasta_grande.py`, `flownc/ui/web_bridge.py`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `flownc/core/folder_monitor.py`, `flownc/core/cnc_files.py` (novo), `flownc/ui/components/program_list_v4.py`, `flownc/tests/test_web_bridge.py`, `flownc/tests/test_folder_monitor.py` (novo), `flownc/tests/qa_agent_test.py`, `flownc/tests/capture_hero_loop.py`, `flownc/tests/capture_marketing_shots.py`, `flownc/core/beta_guard.py` (versão).
Entregas: `docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/` (ANTES-com-gaveta.html, PROTOTIPO-REMOCAO-GAVETA.html, SUGESTAO-ETAPA-06-LISTA-VIRTUALIZADA.html, DECISOES-DA-SESSAO.md).
Retomar com: "continuar"
