# PROTOCOLO DE TESTES — FlowNC

> **Quando ler/usar este documento:** SÓ quando o Mestre pedir para *testar o app /
> fazer os testes práticos / rodar o QA*. Fora disso, **não abrir** (economia de
> contexto). Para executar, basta o comando da seção 2 — não é preciso re-entender nada.

Este é o documento oficial de **testes e validações práticas** do FlowNC: o que é
testado, como rodar de forma otimizada, o que já foi aprendido, o que evitar, e o
histórico das execuções. O "protocolo executável" mora no código
(`flownc/tests/qa_agent_test.py`); este doc é o mapa para usá-lo sem perder tempo.

---

## 1. Resumo em 1 minuto (o que o próximo agente faz)
1. `pytest-qt` já está instalado no venv `flownc/.venv`. (Se faltar: `flownc/.venv/Scripts/python.exe -m pip install pytest-qt`.)
2. Rodar o **harness prático** (dirige o app real como usuário): seção 2.
3. Ler o resultado: console (PASS/FAIL), `flownc/tests/_qa_findings.json` e as imagens em `screenshots/`.
4. Reportar os achados ao Mestre em **lista simples, sem jargão**. **Só corrigir bug depois da aprovação dele.**
5. (Camada rápida automática, complementar) rodar os testes unitários: `flownc/.venv/Scripts/python.exe -m pytest -q`.

---

## 2. Como rodar (otimizado — ~30s)
No diretório `flownc/`:

```
.venv/Scripts/python.exe tests/qa_agent_test.py
```

- **Saídas:** abre a janela real do app, executa os fluxos, e gera:
  - `screenshots/` (na raiz do repo) — 1 imagem por etapa testada.
  - `flownc/tests/_qa_findings.json` — achados estruturados (passou / falhou + reprodução).
  - Console — linhas `[PASS]` / `[FAIL/severidade]` + resumo final.
- **Tempo:** ~30s. **Não trava** (a janela fecha sozinha no fim).
- **Seguro:** usa uma **pasta-sandbox descartável** de programas CNC criada na hora;
  **nunca toca arquivos reais do Mestre**, mesmo na etapa que grava no disco.

---

## 3. Como o teste funciona por dentro (para NÃO re-descobrir do zero)
A interface real do FlowNC é o contrato HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
carregado num `QWebEngineView` e ligado ao Python pela ponte `flownc/ui/web_bridge.py`
(QWebChannel). O harness:
- Sobe a **janela real** (`FlowNCWebShell`) com a **ponte e o backend reais** — é
  end-to-end de verdade: HTML → ponte → núcleo (`core/`) → disco.
- Dirige a tela chamando, via `QWebEnginePage.runJavaScript`, **as mesmas funções
  globais que os botões chamam** (`openImporter`, `switchTab`, `addEdit`, `openConfirm`,
  `executeAll`, `openVerifier`, `removeProgramFromWorkspace`, etc.) e **lê o DOM de volta**.
- Tira **screenshots** com `QWidget.grab().save(...)`.
- Captura **erros de JavaScript** com um hook em `console.error`/`window.onerror`.
- Contorna os **diálogos nativos** de arquivo com *monkeypatch* de `QFileDialog`
  (apontando para a sandbox).

---

## 4. Cobertura atual (o que o protocolo verifica — 17 checagens)
1. **Inicialização** — app abre, HTML carrega, ponte conecta, workspace inicia vazio, 0 erros no boot.
2. **Navegação** — telas Painel / Editor 2D / Verificador / Edições em Lote abrem pelo menu.
3. **Abas do editor de lote** — Substituir / Inserir / Renomear / Remover alternam.
4. **Itens "EM BREVE"** — clicar nos itens do menu não quebra nada.
5. **Importar** — gaveta lista os programas da pasta e leva os marcados para a área.
6. **Fluxo principal** — montar substituição → Conferir (resumo) → Executar **grava no disco** → relatório.
7. **Inputs inválidos** — campos vazios são barrados com aviso.
8. **Ações destrutivas** — remover programa da área **não apaga do disco**.
9. **Estado de erro** — substituir código inexistente gera aviso de conflito.
10. **Executar sem edição** — botão fica desabilitado.
11. **Integridade do disco** — operação inválida não corrompe nem cria arquivos.
12. **Console** — sem erros de JavaScript não-tratados na sessão.

---

## 5. Lições e armadilhas (LER antes de mexer no harness — poupa horas)
- **NÃO tente Playwright/Selenium via CDP.** O DevTools do QtWebEngine não implementa
  `Browser.setDownloadBehavior` e o `connect_over_cdp` **aborta na conexão**. O caminho
  confiável é dirigir por dentro com `runJavaScript` (já é o que o harness faz).
- **`files` não está em `window`.** No HTML, `let files = []` fica no escopo léxico
  global — **não** vira `window.files` (fica `undefined`). Nas checagens use `files`
  **puro** (idem `panelIdx`, `activeTab`...). Funções (`function foo(){}`) ficam em
  `window`, então `window.openVerifier` funciona; variáveis `let/const` não.
- **Console do Windows é cp1252.** Sem `sys.stdout.reconfigure(encoding="utf-8")`,
  imprimir acento/seta (`→`) **derruba o script** com `UnicodeEncodeError`.
- **Diálogos nativos** (escolher pasta/arquivo) **precisam de monkeypatch** de
  `QFileDialog` — JavaScript não controla janela nativa do Windows.
- **Chamadas da ponte a partir do JS são assíncronas** (callback). Não confie no retorno
  imediato; **espere uma condição no DOM** (`wait_for(...)`).
- **"Executar" grava no disco DE VERDADE.** Sempre usar a **sandbox descartável**;
  **jamais** apontar para arquivos reais do Mestre.
- **Ruído ao fechar:** uma linha `GPU state invalid after WaitForGetOffsetInRange` pode
  aparecer no fim — é só o encerramento do QWebEngine, **não é bug**, pode ignorar/filtrar.
- **Ambiente:** o QWebEngine renderiza normalmente nesta máquina Windows; o app carrega
  em ~1,6–2,9s. Roda no desktop (não é headless puro).

---

## 6. Lacunas conhecidas (ainda SEM teste automático — candidatos à próxima rodada)
- **Inserir bloco** de linhas num programa.
- **Editor individual** (abrir um programa, "localizar e trocar" ali dentro e salvar).
- **Tela do Verificador** mostrando o relatório completo com dados (hoje testa só abrir).
- **Salvar "modelo"** de edição para reúso (modal `#modal-savemodel`).

---

## 7. Como adicionar um novo teste (padrão)
No `flownc/tests/qa_agent_test.py`, dentro de `run()`, seguir o padrão:
```python
h.js("<chama a função global / preenche campo>")
ok = h.wait_for("<condição JS verdadeira no DOM>", 5000)
s = h.shot("NN_nome_da_etapa")
rep.ok("Grupo", "descrição do que passou", s) if ok else \
    rep.bug("Grupo", "o que falhou", "erro", "passos p/ reproduzir", "SEVERIDADE", s)
```
Cada bloco em `try/except` para que uma falha não derrube os demais. Severidades:
`CRÍTICO / ALTO / MÉDIO / BAIXO`.

---

## 8. Histórico de execuções
- **27/06/2026 — 1ª rodada completa.** 17/17 fluxos PASS, 0 crashes, 0 erros de JS.
  - **Achado #1 (MÉDIO):** a aba *Renomear* aceitava nome de arquivo proibido (ex.: `a/b`)
    e o erro só aparecia no relatório final da publicação (disco protegido pelo núcleo,
    sem corrupção). Era **regressão da migração Qt→HTML** (a UI Qt antiga já barrava).
  - **Correção (aprovada e aplicada):** validação reativada no HTML (prévia + bloqueio do
    botão) e na ponte (`web_bridge._build_edicao`, ramo `ren`), reaproveitando
    `core.rename_file.nome_invalido`. Regressão coberta por
    `tests/test_web_bridge.py::test_create_edit_rename_nome_invalido_e_rejeitado`.
  - **Suíte:** 211 testes pytest verdes (210 + 1 novo).
  - **B4 (clique acidental → Verificador):** confirmado resolvido — "Abrir no Verificador"
    e "Executar" ficam a ~56px um do outro, o vão entre eles não dispara nada, e só há 2
    caminhos (intencionais) para o Verificador. Sem gatilho oculto.

---

## 9. Entregáveis do protocolo
- `flownc/tests/qa_agent_test.py` — harness prático reutilizável (o protocolo executável).
- `screenshots/` — capturas da última execução.
- `flownc/tests/_qa_findings.json` — achados estruturados da última execução.
- Este documento — `docs/operacional/PROTOCOLO-DE-TESTES.md`.
