# Handoff — FlowNC — 2026-07-13 (Sessão paralela: protocolos reutilizáveis / central_rafael)

Status: infra de protocolos consolidada. Linha principal (mockup Explorer) intocada, aguardando Etapa 2.

Feito nesta sessão (paralela, não mexe no app):
- Refino do PROTOCOLO-AUDITORIA-PADROES para v1.1 (executável): método de extração resolvido, caminhos e nomeação fixados, distinção do PROTOCOLO-AUDITORIA-CLAUDE-MD explicitada.
- Criado o extrator reutilizável `tools/extrair_mensagens_mestre.py` (lê transcripts locais, filtra mensagens do Mestre, flags `--n/--desde/--so-atrito`; testado).
- Fonte única de protocolos = `central_rafael/protocolos/`. Protocolo generalizado pra multiprojeto (seção "Amarrações por projeto"); cópia do FlowNC virou ponteiro. Índice `central_rafael/protocolos/README.md` criado.
- `~/.claude/CLAUDE.md` global agora aponta pra `central_rafael/README.md` (todo projeto lê a central primeiro).
- Descartado o `PLANO-EXECUCAO-PADROES` (era o mesmo que o artefato de saída da auditoria).

Onde parou (linha principal): aguardando "pode seguir" para a **Etapa 2** do mockup Explorer (extinguir chip `G54→G55` — limpar DEMO_STATE, bloquear WCS no "Por código", badge informativo). Plano: `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-3.md` (8 etapas, 0–1 feitas).

Próximo passo: Etapas 2→7 da Rodada 3, uma por vez com gate. (Opcional: rodar a 1ª auditoria de padrões de teste.)

Blockers: nenhum. (Smoke visual das Etapas 0–1 do mockup ainda pendente — Chrome MCP caiu.)

Arquivos tocados: `tools/extrair_mensagens_mestre.py` (novo) · `docs/operacional/PROTOCOLO-AUDITORIA-PADROES-v1.0.md` (→ ponteiro) · `~/.claude/CLAUDE.md` · `central_rafael/protocolos/{PROTOCOLO-AUDITORIA-PADROES-v1.0.md, README.md}`.

Retomar com: "continuar"
