# Memória do Projeto

## Índice

- **Plano único e canônico: `PLAN.md` (raiz)** — segue apenas ele. Laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` = apenas referência detalhada de auditoria.
- Estado atual e próximos passos: `HANDOFF.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md`
- **Contrato visual (fonte única — 2026-06-24):** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — o mockup refinado e aprovado.
- **Design System e Tokens:** `docs/_canonico/03-DESIGN-SYSTEM.html` (verdade dos tokens) + `docs/_canonico/04-DESIGN-SYSTEM.md` (+ `docs/_canonico/05-MAPA-ELEMENTOS.md`).
- **Logomarca = ativo oficial (2026-06-21):** `docs/logo/` (`logo_flownc.png` 1200×186 · `.svg` · `.b64.txt` · `marca_velocidade.png` 3 barras · `flownc.ico` · `tokens.json` · `README.md`), derivado da arte `docs/logo/logo FlowNC.jpeg` por `flownc/tools/gera_brand.py`. Proibido recriar/redesenhar — copiar o ativo.
- **Documentação organizada por ciclo de vida (2026-06-25):** contratos protegidos na pasta numerada `docs/_canonico/`; vivos em `docs/operacional/` (HISTORICO-VERSOES) e na raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`); índice em `docs/README.md`.
- **QA prático + protocolos sob gatilho (2026-06-27):** harness `flownc/tests/qa_agent_test.py` dirige a UI real (HTML/QWebEngine) como usuário — 17/17 fluxos verdes; bug do Renomear (nome inválido) corrigido em HTML+ponte; 211 testes pytest verdes. Dois protocolos vivos lidos **só sob pedido**: `docs/operacional/PROTOCOLO-DE-TESTES.md` (gatilho "fazer os testes") e `docs/operacional/PROTOCOLO-DE-LIMPEZA.md` (gatilho "limpar o projeto"; arquivar≠apagar em `_arquivo/DATA/`). Gatilhos wired em CLAUDE.md/02-CONTEXTO §18/00-LEIA-ME.
- **Fase 2 de Padronização (2026-06-25):**
  - **C1 (`limpeza-rodape-lote`)**: Concluída e arquivada (botões inline no aviso órfão, removido CTA antigo).
  - **C2 (`biblioteca-codigos-e-blocos`)**: Concluída e arquivada (divisão simples/bloco na biblioteca, autocomplete QCompleter e salvamento rápido inline validado).
  - **C3 (`config-edicao-multitipo`)**: Concluída e arquivada (serialização dos 3 tipos de edições na config, migração leve do formato antigo/lista e integração no compositor/lote).
  - **C4 (`linha-de-programa-unica`)**: Concluída e arquivada (componente único FileRow reusado em Lote, Editor e Verificação).
  - **C5 (`tela-verificacao`)**: Concluída e arquivada (tela dedicada de Verificação de códigos em lote real, integrada ao rail e na navegação).
  - **C6 (`persistir-historico`)**: Concluída e arquivada (persistência atômica silenciosa do histórico em disco `history.json`).
  - **C7 (`editor-busca-substituir`)**: Concluída e arquivada (barra de busca compacta em linha única, correção do bug I11/I1 de transbordo e reposicionamento do botão Salvar).
  - **C8 (`conformidade-visual`)**: Concluída e arquivada (padronização de estilos inline para uso exclusivo dos tokens de `theme.py`).
- **Fase 3 (Verificação Final e Fecho) (2026-06-25):**
  - Suíte de 204 testes unitários e de integração 100% verde (pytest).
  - Ruff e mypy 100% limpos e conformes.
  - Sincronização e auditoria final concluídas, app pronto para build e lançamento.
- **Sincronização e Port Fiel do Painel de Lote (2026-06-26):**
  - Compositor de lote adaptado para as 4 abas segmentadas (Substituir, Inserir, Renomear, Remover) com estilo Segmented Control 1:1 com o mockup.
  - Expansão do suporte do motor de inserção para linha 0 (início do programa) e fim do arquivo.
  - Suíte de 206 testes unitários verde, ruff e mypy limpos.
  - Geração do novo executável desktop FlowNC.exe com PyInstaller.
- **Docs sincronizados ao app real + atalhos + 2 bugs (2026-06-28):** documentação canônica alinhada à UI HTML-no-QWebEngine (`07-ARQUITETURA` ganhou "Contrato da ponte": estado JSON + 17 `@Slot`; `AGENTS/CLAUDE/PRD/DECISOES/GUIA/CONTEXTO/LEIA-ME/MAPA/README` dizem que a UI real é o HTML, Qt = fallback). App: atalhos de teclado no HTML (Ctrl+B/1/2/3/0/F/S, Esc); corrigidos o caminho das fontes (`../flownc`→`../../flownc`, IBM Plex agora carrega) e o empacotamento (`web_shell` `_MEIPASS` + `FlowNC.spec` embala HTML/fontes/logo). 211 testes verdes, ruff+mypy limpos. Pendente: validação visual do Mestre, FASE 3 (reorg docs), gerar/testar EXE. Limpeza: `RELATORIO_QA` + 4 changes OpenSpec → `_descarte/`.
- **Editor 2D integrado no Mockup Canônico (2026-06-28):** Implementação completa do Editor 2D interativo com coreografia, tokenização inteligente, snippets semente Fanuc, dicas contextuais na barra-guia, histórico e suporte a atalhos (Ctrl+S, Ctrl+Z, Escape) no mockup `01-PAINEL-CONTRATO-VISUAL.html`. Os 6 novos componentes foram promovidos ao Design System (`03-DESIGN-SYSTEM.html`/`04-DESIGN-SYSTEM.md` v2.1.0) e as baselines visuais do `visual_check.py` foram atualizadas com sucesso (pytest verde com 211 testes passados).
- **Editor 2D — Finalização da Ergonomia no Mockup Canônico (2026-06-28):** Implementada a Fase 3 do plano do Editor 2D. Adicionada a função `rowEdit` para seleção/alternância de arquivos no modo editor. Integrado o estado dirty do Design System no botão de salvar (`#saveBtn` com classe `.dirty`) e sincronizada reativamente a bolinha laranja `.edit-dot` de arquivos modificados na lista. Ocultados as checkboxes (`.chk`) e o contador de selecionados (`#sel-count`) no modo editor. Atualizado o Design System (`03`/`04` v2.2.0). Corrigido o reflow síncrono do `#navInd` ao colapsar/expandir a barra lateral. Pytest verde (213 testes passados) e verificação visual 100% em conformidade com as baselines.
- **Renovação de Build Portátil & Protocolo Automatizado (2026-06-28):** Unificado o empacotamento com caminhos relativos em `FlowNC.spec` e corrigido o script de build `build_exe.ps1` com `--distpath` e `--workpath` para manter a geração do binário isolada em `flownc/dist/FlowNC/` de forma portável. Validada inicialização estável com smoke test de 5 segundos. Criados o protocolo físico `docs/operacional/PROTOCOLO-BUILD-EXE.md` e a skill `build-exe` para automação.
- **Protocolo de loop e plano de refatoração visual pronto (29/06/2026):** O plano externo foi revisado e as 6 lacunas foram mitigadas. Foi salvo o protocolo `docs/operacional/PROTOCOLO-EXECUCAO-LOOP.md` e inicializado `docs/_canonico/loop-state.json` com status "pendente", deixando o loop de refatoração visual (Fases 0 a 3) pronto para ser executado no Claude Code usando o prompt de terminal fornecido.
- **Loop iniciado — Fase 0 em andamento, pausado (29/06/2026, Cowork):** Plano copiado de `.claude/plans/` (inacessível) p/ `docs/_canonico/PLANO-REFAT-VISUAL.md`. Backups `.bak.ciclo-1-tentativa-1` de `01/03/04`. `loop-state.json` = fase_0 `em_andamento`. Gap do DS mapeado: já existem `.btn-rowedit/.btn-rowdel` (só-ícone), `.railtab`, `.exphead/.exprow`, `.snippanel`; faltam C1 `.machine-select`, C2 `.tabs-wrap`, C3 `.sbnav-toggle-composite`, C4 variante ícone+texto, C5 catalogar `.tb-ic`, C6 modal snippet + `.managing`, C7 ajustar grid, C8 catalogar `.model-select`/drawer, C9 DS→2.4.0. **BLOCKER:** python/git não executam pela tool Cowork (ver LESSONS 29/06) → Fase 3 QA e commit são manuais. Nenhum canônico foi editado ainda; retomar Fase 0 com "continuar".
- **Perfis de Máquina e CRUD de Snippets Integrado (29/06/2026):** Implementado o isolamento físico de perfis de máquina CNC (índice em `maquinas/index.json` e arquivos sob `maquinas/<slug>/`). O `app_paths.py` redireciona dinamicamente os diretórios. A bridge Python expõe Slots para chavear/criar máquinas e para CRUD real de snippets da paleta. No HTML `01-PAINEL-CONTRATO-VISUAL.html`, o seletor do topo e a paleta/autocomplete de snippets são reativos ao perfil ativo. Adicionado suporte a `anchor` para inserção com posição `after`. Todos os 225 testes do pytest passaram sem regressões e a verificação visual está 100% verde contra as baselines.


## Nota

O produto se chama FlowNC. A pasta de código é `flownc/`, rodando no venv recriado a partir de `requirements.lock`.
