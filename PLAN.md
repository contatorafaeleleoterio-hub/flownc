# PLAN — Integração e Validação do Editor 2D (Python/Backend)

Status: pronto para execução · última revisão: 2026-06-28

> **Histórico:** A ergonomia, a coreografia e o comportamento visual do Editor 2D foram consolidados no Mockup Canônico (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) e no Design System. Este plano visa garantir a ponte estável (Python WebBridge) ligando a UI às operações físicas de leitura e gravação segura de G-code, com testes unitários e sincronia automática de estados.

## Contexto e Objetivos
1. **Ponte de Leitura/Escrita**: Validar e ajustar os slots de `openEditor` e `saveEditor` em `web_bridge.py` para utilizar as lógicas robustas de arquivos CNC (`core/file_handler.py` e `core/inplace_save.py`), retornando o formato JSON estrito esperado.
2. **Sincronia Automática**: Fazer o backend notificar o JS quando o arquivo for gravado com sucesso no disco para atualizar os metadados do programa (data de modificação, tamanho) de forma transparente.
3. **Escuta de Mudança de Estado**: Ligar a conexão do sinal `stateChanged` da bridge no JavaScript do HTML canônico (`connectBridge`) para garantir reatividade automática.
4. **Testes Automatizados**: Escrever testes no pytest e garantir ruff/mypy sem nenhuma regressão.

---

## Ordem de Execução e Fases

### Fase 1 — Sincronia de Estado no Front (HTML Canônico)
- **F1.1 — Modificar** a função `window.FlowNC.connectBridge` em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` para escutar e conectar o sinal `stateChanged` do `flowNCBridge`, chamando `window.FlowNC.render` com o JSON atualizado.
  → ✔ Concluído quando: o trecho contendo `bridge.stateChanged.connect` estiver integrated.
  → ✖ Se falhar: reverter o arquivo de contrato HTML.

### Fase 2 — Ponte Python (Leitura, Escrita e Atualização)
- **F2.1 — Ajustar** o slot `saveEditor(program_id, content)` em `flownc/ui/web_bridge.py`:
  - Após `salvar_no_lugar` com sucesso, atualizar `p["mod"]` e `p["size"]` do programa correspondente em `self._state["programs"]` através do `_program_from_path(path)`.
  - Chamar `self.stateChanged.emit(self.getState())`.
  - Garantir o retorno do JSON com a estrutura contendo `{"ok": true, "saved": true}` na raiz e na chave `data`.
  → ✔ Concluído quando: salvar arquivo físico atualiza o `self._state` e emite o sinal.
  → ✖ Se falhar: reverter `web_bridge.py`.

### Fase 3 — Testes Unitários e Qualidade
- **F3.1 — Adicionar** testes em `flownc/tests/test_web_bridge.py`:
  - `test_open_editor_sucesso`: mocka o arquivo no disco, chama `openEditor` e valida o retorno.
  - `test_open_editor_erro`: valida o retorno de erro de leitura de arquivo inexistente.
  - `test_save_editor_sucesso_atualiza_metadados`: mocka o arquivo, chama `saveEditor` com modificação e garante que `self._state` e metadados de modificação são atualizados.
  - `test_save_editor_erro`: simula falha ao gravar e valida retorno de erro amigável.
- **F3.2 — Executar** a suíte de testes inteira com `pytest`.
- **F3.3 — Executar** linter `ruff check .` e verificador de tipo `mypy`.
  → ✔ Concluído quando: testes verdes e sem erros no linter/type-checker.

### Fase 4 — Validação de Ponta a Ponta (Manual)
- **F4.1 — Rodar** o aplicativo real (`python main.py` na pasta `flownc`).
- **F4.2 — Abrir** um arquivo CNC no Editor 2D a partir da lista lateral de programas.
- **F4.3 — Realizar modificações** (ex.: copiar e colar um snippet, ver o botão Salvar acender em laranja `.dirty` e a bolinha lateral aparecer).
- **F4.4 — Clicar em Salvar** e certificar-se de que a gravação física ocorreu (mtime alterado), o status dirty sumiu, a bolinha sumiu e a data/tamanho na lista se atualizou automaticamente.
  → ✔ Concluído quando: todos os critérios manuais forem verificados.
