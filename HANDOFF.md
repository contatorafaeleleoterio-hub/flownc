# Handoff — FlowNC — 2026-06-23

> ★ PRIORIDADE PRÓXIMA SESSÃO: Construir o mockup do painel de lote final aprovado em `mockups/FlowNC_painel_final_aprovado.html`. Usar o canônico descritivo `docs/_canonico/PAINEL-LOTE-WSD-v2.md`. O Design System `docs/_canonico/design-system.html` está pronto (colunas, chips, realce de sintaxe).

Status: revisão + absorção de documento canônico externo; prescrições de telas/design removidas dos canônicos.

Feito nesta sessão:
- Revisei o doc externo `C:\Users\USUARIO\Downloads\FLOWNC_DOCUMENTO_CANONICO.md`; corrigi conflitos com o decidido (backup→atômica+dupla SHA-256; stack Electron/React→Python/PySide6; "Biblioteca ISO"→"de Consulta").
- **Absorvi (opção b)** as peças de alto valor nos docs do repo: contrato de domínio CNC + estados + edge cases + rastreabilidade → `ARQUITETURA.md`; não-objetivos/personas/riscos/métricas → `PRD.md`; ponteiros de índice → `CONTEXTO-FLOWNC.md`. Sem criar 2ª "fonte da verdade".
- **Removi prescrições de telas/quantidade/layout** dos canônicos (PRD "Dinâmica de UI"; "barra lateral" no princípio do CONTEXTO; `painel_final_aprovado.html` como "contrato" no ARQUITETURA). Interface = decidida só no design.
- Doc de Downloads virou **espelho** (v2.3.0): stack real, status por RF, sem prescrição de telas; CONTEXTO/ARQUITETURA/PRD prevalecem.

Onde parou: commit `7016ebc` (3 docs canônicos, sem push); LESSONS atualizado.
Próximo passo: a prioridade ★ (mockup do painel) OU decidir o pivô de mockups/fontes ainda pendente no working tree.
Blockers: decisão do Mestre sobre o pivô (não técnico).
Arquivos tocados: `docs/_canonico/{PRD,CONTEXTO-FLOWNC,ARQUITETURA}.md`, `LESSONS.md`, `HANDOFF.md` + espelho em Downloads (fora do repo).
Retomar com: "continuar"
