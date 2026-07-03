# Handoff — FlowNC — 03/07/2026

Status: **Fase 1 concluída + correções pós-Fase 1 feitas + frente de LANÇAMENTO documentada.**

Feito nesta sessão:
- Cores do CodeMirror restauradas (tokenTable+HighlightStyle; bundle regerado) e banner de sincronia Lote→Editor 2D (`.stale-banner`). DS v2.14.0. Verificado headless no QWebEngine; 250 testes verdes.
- Splash de abertura + trava de instância única no exe (main.py + FlowNC.spec + gera_splash.py) — valem do próximo build.
- Frente de lançamento em `docs/PLANEJAMENTO/`: PESQUISA-PAGINA-VENDAS (3 versões A/B/C, 22 imagens, decisões no Anexo D), PLANO-BETA-TESTADORES (expira 01/09/2026; e-mail antes do download via D1), PLANO-PAINEL-ADMIN, IDEIA-SEQUENCIADOR-DE-PRODUCAO (só ideação), PLANO-OTIMIZACAO-PROCESSOS (aguarda priorização).

Onde parou: requisitos da página de vendas fechados; falta só o Gmail (Mestre criando).

Próximo passo: escrever o PLANO DE EXECUÇÃO da página de vendas (etapas: trava de expiração do beta → assets → mockups A/B/C → aprovação → site+D1 → publicação). Alternativa se o Mestre pedir: implementar a trava de expiração (checklist item 3 do PLANO-BETA-TESTADORES).

Blockers: endereço Gmail pendente (contato + lista de leads).

Arquivos tocados: contrato 01, DS 04, codemirror.bundle.js (+fonte), main.py, FlowNC.spec, splash.png, gera_splash.py, 5 docs de PLANEJAMENTO, 02-CONTEXTO, MEMORY.

Retomar com: "continuar — plano de execução da página de vendas"
