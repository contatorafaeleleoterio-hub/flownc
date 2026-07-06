# PLAN — FlowNC (plano vivo)

Status: **ativo** · última revisão: 2026-07-06 (consolidação documental)

> **★ PLANO ATUAL = Correções da auditoria do painel.**
> Fonte única: **`docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`**
> (18 tarefas com índice de acompanhamento — riscar ao concluir, nunca renumerar; tarefas 15–18 já concluídas).
> Relatório dos achados: `00-RELATORIO-AUDITORIA.md` na mesma pasta.

## Onde estamos
- **REDESIGN GERAL (P1 Manual da Marca, P2 Site v2, P3 Imagens, P4 Painel): CONCLUÍDO** ✅ — site v2 publicado, build gerado (sessão 13).
- **Auditoria 06/07:** o plano UX Explorer (dado como 28/28) tinha divergências; decisões refinadas com o Mestre viraram o backlog acima.
- **Próximo passo:** tarefa **1 — Remover Acesso rápido do contrato** (Modelo pequeno), após "pode seguir".

## Fila de frentes (ordem de prioridade)
1. **Correções da auditoria do painel** (frente ATIVA) — `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`.
2. **Refatoração da Página de Vendas** (próxima — só iniciar após a frente 1) — `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/00-PLANO-EXECUCAO.md`. Motivo: página atual saiu com 1 versão em vez das 3 (A/B/C) e a estratégia de copy será refeita. Etapa é só planejamento; nada de código/copy/layout até a etapa 13, com gate do Mestre.

## Pendências fora do backlog (decisão do Mestre)
- `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` — PENDENTE DE EXECUÇÃO desde 02/07; decidir se ainda será rodado ou arquivado.
- `docs/PLANEJAMENTO/PLANO-CAPTURA-EMAIL.md` — pendências do Mestre (Resend/teste celular); prazo próprio "Remover até 18/07".

## Regras de processo (não rediscutir)
- **MOCKUP/CONTRATO PRIMEIRO:** toda mudança visual nasce no DS (`03`/`04`) → contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` → app (`flownc/`). Sem "port aproximado"; conferir fidelidade item a item.
- **UI real = HTML no QWebEngine** (`flownc/ui/web_shell.py`); lógica em `flownc/ui/web_bridge.py`.
- **Pausar a cada etapa** e esperar "pode seguir" do Mestre.
- **Verificar sem regressão:** testes pelo venv `flownc/.venv` (PySide6 6.11.1).
- **Acompanhamento de plano:** regra global do `~/.claude/CLAUDE.md` — índice numerado, riscar concluídas, resumo no início/fim de sessão.

---

### Arquivado
- Redesign Geral (P1–P4) concluído 06/07/2026; planos em `docs/PLANEJAMENTO/REDESIGN-GERAL/` (referência).
- Refatoração do Painel (9 itens) concluída 02/07/2026.
- Plano UX Explorer (28 etapas) executado até 06/07 e **revisado pela auditoria** — divergências viraram o backlog atual; docs marcados como revisados/superados.
