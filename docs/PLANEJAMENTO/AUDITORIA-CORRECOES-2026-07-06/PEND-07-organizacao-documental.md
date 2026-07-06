# PEND-07 — Organização documental de docs/PLANEJAMENTO

**Severidade:** 🟡 · **Status:** ✅ **EXECUTADO em 06/07/2026** — ver `_arquivo/2026-07-06/MANIFESTO.md`. Itens 1, 2 e 4 concluídos; do item 3, arquivados `PLANO-MELHORIAS-PAGINA-VENDAS`, `PLANO-EXECUCAO-AUDITORIA-REFATORACAO` e `PROMPT-PROXIMA-SESSAO-UX-EXPLORER`; mantidos com ressalva `PLANO-VERIFICACAO-REFATORACAO.md` (PENDENTE DE EXECUÇÃO — precisa de decisão do Mestre se ainda será rodado), `PLANO-CAPTURA-EMAIL.md` (pendências do Mestre + prazo próprio 18/07) e os `PLANO-UNIFICADO-UX-EXPLORER*.md` (arquivar após as tarefas 1–14 do backlog).

## Problemas verificados

1. **Exclusão não commitada:** a pasta `docs/PLANEJAMENTO/ANALISE-MELHORIAS-UX-2026-07-02/` (26 arquivos) foi apagada do disco mas a exclusão está pendente no git. Decidir: confirmar exclusão via commit (conteúdo permanece recuperável no histórico) ou restaurar e arquivar em `docs/_arquivo/` conforme protocolo. **Recomendado:** restaurar + arquivar (protocolo manda mover, não apagar).
2. **Planos superados sem cabeçalho SUPERADO:** o plano unificado (§Origem) determina que `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` e `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md` recebam cabeçalho `SUPERADO` apontando para ele — **não foi feito** (o primeiro ainda diz "Pendente de aprovação").
3. **Planos concluídos ainda na pasta viva** (candidatos a `docs/_arquivo/AAAA-MM-DD/`): `PLANO-UNIFICADO-UX-EXPLORER*.md` (dado como concluído, mas SÓ arquivar após quitar PEND-01..06), `PLANO-EXECUCAO-AUDITORIA-REFATORACAO.md`, `PROMPT-PROXIMA-SESSAO-UX-EXPLORER.md`, `PLANO-VERIFICACAO-REFATORACAO.md`, `PLANO-CAPTURA-EMAIL.md` (verificar se concluído), `PLANO-MELHORIAS-PAGINA-VENDAS.md` (superado pelo REDESIGN-GERAL/PLANO-02?).
4. **Backup solto em pasta canônica:** `docs/_canonico/03-DESIGN-SYSTEM.html.bak.ciclo-1-tentativa-1` — mover para arquivo ou remover (pasta canônica é protegida; backup não é contrato).

## Documentos VÁLIDOS (não tocar)
`REDESIGN-GERAL/` (frente ativa) · `PLANO-BETA-TESTADORES.md` · `PLANO-PAINEL-ADMIN.md` · `Manual_Programacao_Fanuc_CNC.md` (fonte da Referência Fanuc) · `MAPEAMENTO-MOTOR-DE-LOTE.md` · `IDEIA-SEQUENCIADOR-DE-PRODUCAO.md` · `ANALISE-PADROES-DE-TRABALHO-2026-07-03.md` · `PLANO-EXECUCAO-PAGINA-VENDAS.md` (conferir status) · esta pasta `AUDITORIA-CORRECOES-2026-07-06/`.

## Execução (após "pode seguir")
Seguir `docs/operacional/PROTOCOLO-DE-LIMPEZA.md`: propor lista final → aprovação → `git mv` para `docs/_arquivo/2026-07-06/` + `MANIFESTO.md`.
