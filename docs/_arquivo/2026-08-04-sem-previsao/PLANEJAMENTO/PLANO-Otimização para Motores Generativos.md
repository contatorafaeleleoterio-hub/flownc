# PLANO — Verificação da Refatoração do Painel (itens 01–09)
> Status: **PENDENTE DE EXECUÇÃO** · Criado em 2026-07-02.
> Origem: os 9 itens de `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/` foram dados como concluídos em 30/06 (232 testes verdes) e a pasta foi arquivada em `_arquivo/2026-07-02/`. Este plano audita se **tudo foi implementado conforme o solicitado** antes do lançamento.

## Objetivo
Conferir, item a item, que o comportamento entregue no app corresponde ao que cada plano pedia — sem confiar apenas no status "concluído". Nenhuma correção é feita durante a auditoria: achados são reportados ao Mestre para aprovação.

## Método (por item)
1. Ler o plano original do item em `_arquivo/2026-07-02/docs/PLANEJAMENTO/REFATORACAO-2026-06-29/ITEM-0N-*.md` (meta + critérios de aceite).
2. Verificar no código (`arquivo:linha`) e/ou no app rodando que o critério foi atendido.
3. Marcar: ✔ conforme · ✎ parcial (o que falta) · ✖ não conforme.
4. Ao final, rodar a suíte (`pytest` via `flownc/.venv`) + QA real (`flownc/tests/qa_agent_test.py`) e o **Protocolo de Revisão Visual** (`docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`) nas telas tocadas.

## Itens a auditar (o que conferir em cada um)
| Item | O que foi prometido | Onde conferir |
|---|---|---|
| 07 — Config inicial | 5 máquinas MAQ-01..05, campo `command`, biblioteca semeada | `flownc/core/machine_store.py` |
| 08 — Seletor de comando | dialeto persistido por máquina ativa; snippets por dialeto | `machine_store.py` + contrato `01` (menu de comando real, não "Em breve") |
| 02 — Bug de seleção | desmarcar programa encerra o estado "editando" | `flownc/ui/web_bridge.py` (`selectProgram`) |
| 03 — Reset pós-execução | `_reset_edits()` após publicar/cancelar | `web_bridge.py` |
| 04 — Limpar edições | botão de descarte manual reusa `_reset_edits()` | contrato `01` + `web_bridge.py` |
| 05 — Marca "Editado" | ✓ discreto derivado dos chips | contrato `01` |
| 06 — Modelos salvos | popover de setups, "Salvar modelo" acende/desabilita, isolado por máquina | contrato `01` + `flownc/core/models_store.py` |
| 09 — Menu do usuário | avatar/nome neutro "Convidado" | contrato `01` |
| 01 — Performance | listener delegado no `#ecode`, cache por `mtime`, leitura preguiçosa no scan | contrato `01` + `flownc/core/file_handler.py`; re-medir com pasta grande |

## Critério de conclusão
Tabela acima 100% marcada (✔/✎/✖ com evidência), testes verdes, QA sem achado novo, revisão visual aprovada. Relatório curto ao Mestre em lista simples; correções só após aprovação.
