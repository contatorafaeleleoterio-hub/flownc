# Handoff — FlowNC — 27/06/2026

Status: missão de QA prática concluída + 1 correção + 2 protocolos novos (testes e limpeza)

Feito nesta sessão:
- **QA prático ponta a ponta** do app real (HTML no QWebEngine + ponte): harness `flownc/tests/qa_agent_test.py` que dirige a UI como usuário (importar→substituir→conferir→publicar grava no disco), captura screenshots e erros de JS. 17/17 fluxos PASS. Relatório em `RELATORIO_QA.md`.
- **Bug #1 corrigido:** aba Renomear aceitava nome inválido (ex.: `a/b`) e só falhava no relatório final. Validação reativada no HTML (prévia+bloqueio) e na ponte (`web_bridge._build_edicao` ramo `ren`, reusa `core.rename_file.nome_invalido`). Teste de regressão em `test_web_bridge.py`. **211 testes pytest verdes**.
- **B4 confirmado resolvido:** "Abrir no Verificador" e "Executar" a ~56px; vão entre eles não dispara nada; só 2 caminhos intencionais ao Verificador.
- **Protocolo de testes:** `docs/operacional/PROTOCOLO-DE-TESTES.md` (como rodar, armadilhas, histórico).
- **Protocolo de limpeza/arquivamento:** `docs/operacional/PROTOCOLO-DE-LIMPEZA.md` (arquivar≠apagar, proposta+aprovação, `_arquivo/DATA/`+manifesto).
- **Guias religados** (CLAUDE.md, 02-CONTEXTO §18, 00-LEIA-ME): gatilhos "fazer os testes" e "limpar o projeto" → abrir o protocolo certo só sob pedido.
- `.gitignore`: ignora `screenshots/` e `flownc/tests/_qa_findings.json` (artefatos regerados).

Onde parou: tudo implementado, testado e documentado; commit feito (sem push).
Próximo passo: lacunas de QA sem teste automático (inserir bloco, editor individual, tabela do Verificador com dados, salvar modelo) — rodar quando o Mestre pedir "fazer os testes".
Blockers: nenhum.
Retomar com: "continuar"
