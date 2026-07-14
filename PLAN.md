# PLAN — FlowNC (plano vivo)

Status: **ativo** · última revisão: 2026-07-06 (consolidação documental)

> **★ PLANO ATUAL = Correções da auditoria do painel.**
> Fonte única: **`docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`**
> (18 tarefas com índice de acompanhamento — riscar ao concluir, nunca renumerar; tarefas 15–18 já concluídas).
> Relatório dos achados: `00-RELATORIO-AUDITORIA.md` na mesma pasta.

## Onde estamos
- **REDESIGN GERAL (P1 Manual da Marca, P2 Site v2, P3 Imagens, P4 Painel): CONCLUÍDO** ✅ — site v2 publicado, build gerado.
- **Auditoria de Copy:** Análise e refinamento da [AUDITORIA-360.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md) concluídos. Propostas salvas no projeto em [REFINAMENTO-AUDITORIA-COPY.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/REFINAMENTO-AUDITORIA-COPY.md) com 2 versões de copy refinada por bloco.
- **Próximo passo:** Validação/escolha das versões de copy pelo Mestre e aplicação nos arquivos HTML (`site/index.html`, `site/mobile.html` e `site/v3/`).

## Fila de frentes (ordem de prioridade — revista 14/07/2026)
1. **Decidir o destino da página storytelling `site/v3/d.html`** (copy Cenário 1 D1–D7, aprovada e congelada, pronta mas fora do ar): publicar no lugar do `index.html` atual, rodar A/B, ou manter parado. Enquanto isso, `index.html`/`mobile.html` seguem com a copy v2 (`REFINAMENTO-AUDITORIA-COPY.md`) — decisão do Mestre pendente separadamente.
2. **Correções da auditoria do painel** — `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` (tarefas 1–14). Retomar após fechar a copy.
3. **Refatoração da Página de Vendas — restante** (etapas 1–2 e 7–14) — após consolidar copy e auditoria técnica.

## Pendências fora do backlog (decisão do Mestre)
- `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` — PENDENTE DE EXECUÇÃO desde 02/07; decidir se ainda será rodado ou arquivado.
- `docs/PLANEJAMENTO/PLANO-CAPTURA-EMAIL.md` — pendências do Mestre (Resend/teste celular); prazo próprio "Remover até 18/07".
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
