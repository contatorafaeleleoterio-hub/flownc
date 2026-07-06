# Auditoria — Plano UX Explorer vs. estado real — 2026-07-06

> **REVISÃO 06/07 (pós-entrevista):** todas as decisões foram fechadas com o Mestre. **A fonte única vigente é `02-BACKLOG-REFINADO.md`** (18 tarefas + índice de acompanhamento). Este relatório e os PEND-XX são registro dos achados; onde houver conflito, vale o backlog refinado. Decisões que substituem trechos abaixo: barra de ações permanece (só o Acesso rápido sai); a lista NÃO volta ao layout antigo — recebe a nova ordem oficial de colunas (com Tipo antes de Modificado, botão textual "Editor 2D", indicadores alinhados); botão do menu retrátil vira retangular sutil; testes embutidos aceitos. Novos requisitos incorporados: estado inicial minimalista + pulsação laranja + guia automático pós-boas-vindas + revisão do guia. PEND-07 e PEND-08 foram executados na consolidação documental de 06/07.

**Plano auditado:** `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md` + `PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md` (28 etapas G0→Z1, dado como "concluído 28/28" no commit `32bef7b`).
**Método:** verificação estática no contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `flownc/ui/web_bridge.py`, `flownc/core/` e `flownc/tests/` — sem alterar código.
**Regra desta pasta:** cada pendência tem um documento `PEND-XX-*.md` e é tratada isoladamente, com gate "pode seguir" do Mestre.

## Quadro por etapa do plano

| Etapa | Descrição | Status verificado |
|---|---|---|
| G0, A1a, A1b | Preparação + anatomia da linha no DS | ✅ Implementado (DS descreve a linha; componentes catalogados) |
| A2 | Densidade — 10 programas visíveis sem scroll (1366×768) | ❌ **Reprovado pelo Mestre** — lista não exibe 10 programas. Sem `min-height`/altura travada em `.exprow`; critério não garantido. → PEND-01 |
| B1 | Coluna Tipo (backend + coluna `.col-tp`) | ⚠️ **Parcial/incorreto** — backend tem `"type"` (`web_bridge.py:147`) e teste `test_file_type_formatting.py` passa, mas **a coluna NÃO existe no contrato** (grade de 8 colunas em `01:475/484` não tem Tipo; nenhum `.col-tp` no HTML). → PEND-05 |
| B2 | Avisos em coluna própria | ✅ `col-warn`/`warn-slot` presentes (`01:1690/3356`) |
| B3 | Reposicionar Editar/Excluir | ✅ `act-edit` após nome, `act-del` no fim (`01:3355/3360`) |
| B4 | Overflow `+N` + compactação `chip-editing` | ✅ Presente (`chip-more`, `chip-editing` no render) |
| C1 | Seleção Windows Explorer + teclado + marquee | ✅ Presente (`marquee-box`, handlers em `file-rows`) |
| C2 | Busca jump-to-match não destrutiva | ✅ `jumpToFileMatch` + debounce + Enter/F3 (`01:2286+`) |
| C3a/C3b | Barra de ações do explorer + bridge | ⚠️ **Implementado, mas contestado** — barra existe (`01:1669-1682`) com **Acesso rápido**, que o Mestre declara NÃO solicitado e manda remover; além disso o quick access tem fallback stub ("ainda não está disponível neste fluxo", `01:2793`). → PEND-03 |
| D1/D2 | Monitor de pasta + status live | ✅ `flownc/core/folder_monitor.py` existe; `#folder-sync-status` no contrato; testes em `test_web_bridge.py` (não há arquivo dedicado `test_folder_monitor.py` previsto no §5) → PEND-06 |
| E1/E2 | Sidebar: recolhimento automático + sem scroll | ⚠️ Código existe (`collapseSidebarForImporter`, `overflow-y:hidden`, persistência `flownc.sidebarCollapsed`), mas o Mestre reporta que **o botão do menu retrátil não recebeu as alterações solicitadas**. → PEND-04 |
| F1/F2 | Estado `chip-editing` Salvar/Cancelar | ✅ Presente no contrato e render |
| G1/G2 | Migração máquinas MAQ-01..05 | ✅ `flownc/data/maquinas/maq-01..05` + `_legado-torno-nardini`; testes em `test_machine_store.py` |
| H1/H2 | Referência Fanuc read-only | ✅ Superfície `manual-nav`/`manual-body` no contrato |
| I1/I2 | Bug report offline-first | ✅ Modal + `test_bug_report.py` |
| J1/J2 | Modo guiado | ✅ Presente (marcadores "guided" no contrato) |
| K1 | Microinterações + reduced-motion | ✅ `prefers-reduced-motion` presente (5 ocorrências) |
| Z1 | Verificação final | ⚠️ Testes verdes reportados (276/276), mas a homologação **visual/manual** falhou na prática — os itens acima contestados pelo Mestre não passaram pelo protocolo de revisão visual com aprovação. |

## Resumo

- **Corretos:** B2, B3, B4, C1, C2, D1, D2, F1, F2, G1, G2, H1, H2, I1, I2, J1, J2, K1.
- **Parciais/incorretos:** A2 (densidade não atingida), B1 (coluna Tipo só no backend), C3 (quick access stub), E1/E2 (botão do menu sem as alterações pedidas).
- **Divergentes do solicitado:** Acesso rápido (Mestre determina remoção), layout/formato geral da lista (Mestre determina retorno ao comportamento anterior).
- **Não implementados:** coluna Tipo na UI; teste dedicado `test_folder_monitor.py`.

## Pendências (uma por documento)

| ID | Título | Severidade |
|---|---|---|
| [PEND-01](PEND-01-lista-10-programas.md) | Lista não exibe 10 programas visíveis | 🔴 |
| [PEND-02](PEND-02-layout-lista-reverter.md) | Layout/formato da lista inadequado — reverter ao comportamento anterior | 🔴 |
| [PEND-03](PEND-03-remover-acesso-rapido.md) | Remover "Acesso rápido" (não solicitado) | 🔴 |
| [PEND-04](PEND-04-botao-menu-retratil.md) | Botão do menu retrátil sem as alterações solicitadas | 🟡 |
| [PEND-05](PEND-05-coluna-tipo-inconsistente.md) | Coluna Tipo: backend sem UI — decidir completar ou remover | 🟡 |
| [PEND-06](PEND-06-teste-folder-monitor.md) | Teste dedicado do monitor de pasta ausente | 🟢 |
| [PEND-07](PEND-07-organizacao-documental.md) | Organização documental (SUPERADO, arquivamento, exclusão não commitada) | 🟡 |
| [PEND-08](PEND-08-contradicao-plan-handoff.md) | Contradição de status entre PLAN.md e HANDOFF.md | 🟢 |

> ⚠️ **Nota de escopo:** o "Acesso rápido" e a meta de "10 programas" ESTÃO no plano unificado aprovado (C3 e A2). A contestação do Mestre em 06/07 prevalece sobre o plano — as pendências registram a nova decisão; ao executá-las, atualizar o plano-base com cabeçalho de revisão.
