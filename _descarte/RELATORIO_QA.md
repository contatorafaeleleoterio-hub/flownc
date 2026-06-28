# Relatório de QA — FlowNC — 27/06/2026

Agente de QA autônomo dirigindo o aplicativo **real** (não mocks): app aberto,
HTML carregado no QWebEngine, ponte QWebChannel conectada ao backend Python, e os
fluxos exercitados clicando/digitando como um operador faria — incluindo gravação
real no disco (em pasta-sandbox descartável, nunca arquivos do usuário).

## Stack Identificada
- **App desktop Windows**, Python 3.11+ / PySide6 6.11.1 (venv `flownc/.venv`).
- Ponto de entrada: `flownc/main.py` → `FlowNCWebShell` (`QMainWindow` + `QWebEngineView`).
- **A interface é HTML**: o contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  (1878 linhas) é carregado no navegador embutido e conversa com o Python pela
  ponte `flownc/ui/web_bridge.py` (`QWebChannel`). Cliques no HTML chamam métodos
  Python reais (escolher pasta, importar, montar edição, conferir, publicar, verificar).
- Núcleo estável em `flownc/core/` (gravação in-place atômica + SHA, renomeação em
  2 fases, matcher). 210 testes unitários pytest verdes — porém **nenhum** exercitava
  a UI HTML real ponta a ponta como usuário (lacuna que este agente cobre).
- Fluxo principal do produto: importar pasta CNC → marcar programas → montar edições
  (Substituir / Inserir / Renomear / Remover) → **Conferir** (simulação) → **Executar**
  (grava no disco) + **Verificador em Lote**.

## Ferramenta de Teste Utilizada
**`pytest-qt` + condução do HTML real via `QWebEnginePage.runJavaScript`** (harness
próprio em `flownc/tests/qa_agent_test.py`).

Por quê, e o que foi descartado na pesquisa (Fase 2):
- **Playwright / CDP — descartado.** Bug conhecido: o servidor DevTools do QtWebEngine
  não implementa `Browser.setDownloadBehavior`, e o `connect_over_cdp` do Playwright
  **aborta na conexão**. Não é confiável para este tipo de app.
- **pyautogui / computer-use (cliques por pixel) — descartado.** Dirige a janela real
  incluindo diálogos nativos, mas é lento, frágil e não vira teste reutilizável.
- **Escolhido:** subir a janela real (com a ponte e o backend reais) e dirigir o HTML
  por dentro, chamando as mesmas funções globais que os botões chamam, lendo o DOM de
  volta. Captura de **console errors** (via hook em `console.error`/`window.onerror`),
  **screenshots** via `QWidget.grab()`, e *monkeypatch* do `QFileDialog` para contornar
  os diálogos nativos do Windows. É end-to-end de verdade: HTML → ponte → core → disco.

Ambiente confirmado funcionando: app abre e renderiza em **~1,6–2,9 s**; QWebEngine
desenha normalmente nesta máquina.

## Resultados por Fluxo

### ✅ Passou (17/17 fluxos)
- **Inicialização** — app abre, HTML carrega, ponte conecta, workspace inicia vazio
  com estado-vazio visível; **0 erros de JavaScript** no boot. (`01_inicializacao.png`)
- **Navegação** — as 4 telas reais (Painel, Editor 2D, Verificador em Lote, Edições em
  Lote) abrem pelo menu lateral. (`02_nav_*.png`)
- **Navegação · abas** — as 4 abas do editor (Substituir/Inserir/Renomear/Remover)
  alternam corretamente. (`02_abas_compositor.png`)
- **Itens "EM BREVE" do menu** — clicar nos 12 itens da barra lateral (incl. os
  desativados) **não gera erro nem crash**.
- **Importar** — gaveta de importação abre listando os programas da pasta; selecionar e
  "Adicionar à área de trabalho" traz os 3 programas para a área. (`03a`, `03b`)
- **Fluxo principal (substituir → conferir → publicar)** — substituição M08→M09 montada
  e aplicada aos marcados (chips visíveis); **Conferência** mostra "3 Programas · 3
  Alterações · 0 Avisos"; **Executar grava no disco de verdade** (O0001.nc: `N20 M08`
  virou `N20 M09`) e o relatório confirma "Todas as alterações aplicadas com sucesso".
  (`04a`, `04b`, `04c`)
- **Inputs inválidos — campos vazios** — adicionar edição sem "De/Para" é barrado com
  aviso claro: *"Preencha 'De' e 'Para'"*. (`05a`)
- **Ações destrutivas — remover programa** — ✕ remove o programa da área (3→2) e **não
  apaga o arquivo do disco** (sandbox intacto). (`05c`)
- **Estado de erro — código ausente** — substituir um código que não existe (G99) gera
  **aviso de conflito** e incrementa o contador de avisos. (`06a`)
- **Estado de erro — Executar sem edição** — botão **Executar** corretamente desabilitado.
- **Integridade do disco** — publicar uma renomeação inválida **não corrompe nem cria
  arquivos**: o backend rejeita e o disco permanece exatamente como estava.
- **Console** — nenhum erro de JavaScript não-tratado durante toda a sessão de QA.

### ❌ Falhou
Nenhuma falha de **integridade/crash**. Há **1 defeito de usabilidade** (abaixo).

## Bugs Encontrados (ordenados por severidade)

| # | Descrição | Severidade | Reprodução |
|---|-----------|-----------|------------|
| 1 | **Renomear aceita nome de arquivo inválido sem validar na hora.** A aba *Renomear* deixa montar e adicionar uma edição com prefixo contendo caractere ilegal de caminho (ex.: `a/b`). O botão "Adicionar edição" fica habilitado, o chip é criado (`a/b001.nc`) e a UI mostra prévia como se fosse válida. O erro só aparece **no final**, no Relatório de Execução: *"O0001.nc: Nome invalido: nao pode conter /"*. O backend protege o disco (nada é gravado/corrompido), mas o operador perde a viagem e só descobre depois de "Executar", possivelmente no meio de um lote grande. | **MÉDIO** | Importar ≥1 programa → marcar 1 → aba *Renomear* → prefixo `a/b` → "Adicionar edição" (passa) → Executar → erro só no relatório final. Screenshot: `screenshots/05b_rename_invalido.png` |

Observações de contexto sobre o item #1:
- **Regressão de migração.** A UI Qt antiga tinha guarda para isso
  (`test_compositor_rename_nome_invalido_bloqueia` em `tests/test_ui_smoke.py`), que
  bloqueava nomes inválidos no compositor. Essa validação **não foi reimplementada** na
  UI HTML nem na ponte (`web_bridge._build_edicao`, ramo `ren`).
- **Não é risco de dados:** `core` valida na gravação e mantém o disco intacto.

## Recomendações de Correção (não aplicadas — aguardando aprovação)
1. **Item #1 — validar o nome de renomeação cedo.** Reaproveitar a regra de nome de
   arquivo já existente no `core` para: (a) desabilitar "Adicionar edição"/mostrar prévia
   de erro no HTML quando o prefixo tiver caractere inválido (`\ / : * ? " < > |`); e/ou
   (b) rejeitar em `web_bridge._build_edicao` (ramo `ren`) antes de virar chip, devolvendo
   `_err(...)` para o toast. Espelhar a mesma checagem que o `core.rename_file` aplica,
   para o usuário ser avisado na hora, não no relatório final.
2. **Cobertura automatizada.** Promover este harness (`qa_agent_test.py`) a um teste de
   fumaça ponta-a-ponta no CI (modo headless quando possível), garantindo que a migração
   HTML não volte a perder guardas que a UI Qt tinha.
3. **Conferência preventiva (sugestão de UX).** A tela de Conferência poderia listar
   edições "garantidamente falhas" (nome inválido, código ausente em todos os alvos) como
   avisos *antes* de Executar, não só os conflitos de código.

## Status da Correção
- **Bug #1 — CORRIGIDO e verificado (27/06/2026).** Validação de nome reativada em
  duas camadas, reaproveitando `core.rename_file.nome_invalido`:
  - **HTML** (`01-PAINEL-CONTRATO-VISUAL.html`): prévia ao vivo mostra *"Nome inválido:
    não pode conter …"* e o botão "Adicionar edição" não cria a edição (toast bloqueia).
  - **Ponte** (`web_bridge._build_edicao`, ramo `ren`): rejeita com `{ok:false,error}`
    antes de virar chip — defesa mesmo se a UI for contornada.
  - Verificado dirigindo o app: `a/b` é bloqueado (prévia+toast, nenhum chip); a ponte
    devolve erro para `x:y`; `FURO_` válido segue funcionando (`O0001.nc → FURO_001`).
  - Regressão coberta: `tests/test_web_bridge.py::test_create_edit_rename_nome_invalido_e_rejeitado`.
  - **211 testes pytest verdes** (210 + 1 novo), zero regressões.

## Entregáveis
- `RELATORIO_QA.md` — este relatório.
- `flownc/tests/qa_agent_test.py` — harness reutilizável (17 fluxos, screenshots,
  captura de console). Rodar com `flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py`.
- `screenshots/` — 17 capturas dos estados testados.
- `flownc/tests/_qa_findings.json` — achados estruturados (saída da última execução).
