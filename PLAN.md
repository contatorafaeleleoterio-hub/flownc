# PLAN — FlowNC (2 ajustes — gaveta de importação + excluir programa)

status: pronto · última revisão: 2026-06-28

> **Histórico (encerrado):** o plano de finalização do FlowNC (fases C1–C8 + verificação final) foi **100% concluído e arquivado em 25/06/2026**. Em **28/06/2026**, a implementação do **Editor 2D** (Fase 2) foi completamente finalizada no Mockup Canônico (`01-PAINEL-CONTRATO-VISUAL.html`) e seus componentes promovidos ao Design System (`03-DESIGN-SYSTEM.html`/`04-DESIGN-SYSTEM.md`), passando com sucesso em todos os testes unitários (`pytest`) e testes de pixel a pixel (`visual_check.py check`). Este `PLAN.md` foi reiniciado originalmente em 27/06/2026 para conter apenas os 2 ajustes abaixo, já implementados pelo Mestre. Detalhe completo do histórico vive em `docs/_canonico/02-CONTEXTO-FLOWNC.md` e nas changes em `openspec/changes/archive/`.

## Contexto
O FlowNC já roda na interface real (o contrato HTML é carregado dentro da janela do app e ligado ao backend Python). Ao testar, o Mestre pediu dois ajustes no jeito de trazer programas para editar. Este plano cobre **somente esses dois ajustes**.

## Definições (referência — não são passos)
- **Área de trabalho** — a lista central de programas no app; são os arquivos que vão ser editados em lote. No estado, é a lista `state["programs"]`.
- **Gaveta lateral** — painel que desliza pela direita da tela (elemento `side-panel` no HTML). Já existe e tem dois modos: "editar G-code" (`mode-edit`) e "importar" (`mode-import`). Hoje o modo "importar" só funciona na versão de demonstração; falta ligá-lo no app real.
- **Bridge** — arquivo `flownc/ui/web_bridge.py`, classe `FlowNCBridge`. É a "ponte" que liga os cliques da tela HTML às funções reais em Python. Métodos expostos ao JS levam o decorador `@Slot(...)`.
- **Contrato HTML** — `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. **É a própria tela do app** (a janela carrega esse arquivo). Editar esse arquivo = editar o app, não um desenho à parte.
- **Disco** — a pasta real no computador. "Remover da área" NÃO apaga do disco; só tira da lista do app.
- **Estado / `state`** — o dicionário JSON que a bridge envia para a tela (tem `programs`, `selectedProgramIds`, `folder`, etc.). É devolvido por `getState()`.
- **`_paths` / `_import_paths`** — dicionários Python na bridge `{nome_do_arquivo: Path}` que guardam o caminho real de cada arquivo (`_paths` = já na área de trabalho; `_import_paths` = candidatos da gaveta).

## Reuso — o que JÁ existe (não recriar)
- **`removeProgram(program_id)`** na bridge (`web_bridge.py`, ~linhas 169–180): já remove um programa de `state["programs"]` e de `self._paths` **sem tocar no disco**. O Ajuste 2 só liga um botão a ela; **não reimplementar**.
- **`_program_from_path(path)`** na bridge: monta o dict de um programa (`id/name/path/mod/size/chips`) no formato que a tela espera. Usar esta função sempre que precisar montar um item de programa.
- **`_CNC_SUFFIXES`** na bridge: conjunto de extensões reconhecidas como CNC; usar na varredura da pasta.
- **Modo "importar" da gaveta** no contrato HTML: o HTML (`mode-import`, `imp-list`, botão "Adicionar à área de trabalho") e as funções JS `renderImporter()`, `toggleImport()`, `addImportedToWorkspace()` **já existem** e funcionam na demonstração. O Ajuste 1 liga esse fluxo à bridge; **não recriar o HTML/CSS da gaveta**.
- **`refreshEmpty()`, `renderFiles()`, `updateStats()`, `_applyState()`, `toast()`, `closePanel()`, `openPanelShell()`, `setPanelMode()`** no JS: funções já existentes a serem reutilizadas.

## Ordem de execução e dependências (obrigatória)
1. Confirmar repo limpo (`git status`).
2. Backend primeiro: **A1.1 → A1.8**.
3. Validar o backend isolado com o teste **A3.2** logo após A1.7 (não depende do frontend).
4. Frontend do Ajuste 1: **A1.9 → A1.16** (dependem do backend já pronto, pois leem `state["importFolder"]`).
5. Ajuste 2: **A2.1 → A2.6** (independem do Ajuste 1).
6. Testes **A3.1–A3.3** e verificação **V.1 → V.6** (V.* dependem de todo o resto pronto).

---

## Ajuste 1 — a pasta abre na gaveta para escolher e importar

**Como está hoje:** clicar "Adicionar programas" → seletor de pasta do Windows → **todos** os arquivos CNC entram direto na área de trabalho.
**Como deve ficar:** clicar "Adicionar programas" → seletor de pasta do Windows → os arquivos aparecem **listados na gaveta** com caixas de seleção → o Mestre marca os que quer → "Adicionar à área de trabalho" → **só os marcados** entram.

### Passos atômicos — backend (`flownc/ui/web_bridge.py`)
- **A1.1 — Adicionar** o atributo `self._import_paths: dict[str, Path] = {}` no `__init__` de `FlowNCBridge`.
  → ✔ Concluído quando: `_import_paths` aparece declarado no `__init__`.
  → ✖ Se falhar: erro de sintaxe/import — reverter `web_bridge.py`; risco baixo.
- **A1.2 — Adicionar** a chave `"importFolder": None` ao dicionário devolvido por `initial_web_state()`.
  → ✔ Concluído quando: `initial_web_state()` retorna um dict que contém a chave `importFolder`.
  → ✖ Se falhar: se `getState()` parar de serializar, conferir que o valor é JSON-serializável (`None`/dict simples) e reverter.
- **A1.3 `[CRÍTICO]` — Alterar** `pickFolder()` para, após o usuário escolher a pasta: (a) varrer os arquivos cujo sufixo está em `_CNC_SUFFIXES`; (b) preencher `self._state["importFolder"]` com `{"path": str(base) + "\\", "programs": [_program_from_path(p) for p in arquivos]}`; (c) setar `self._state["folder"] = str(base) + "\\"`; (d) **não** alterar `self._state["programs"]`. Depende de: A1.1, A1.2.
  → ✔ Concluído quando: após escolher uma pasta, `state["programs"]` fica inalterado, `state["folder"]` é o caminho escolhido e `state["importFolder"]["programs"]` traz os arquivos da pasta.
  → ✖ Se falhar: é o coração do ajuste — se os programas somem da área ou não aparecem na gaveta, **reverter e refazer**; **não seguir** para o frontend enquanto o `state` não estiver correto (validar com o teste A3.2 antes de ligar a tela).
- **A1.4 — Preencher** `self._import_paths = {p.name: p for p in arquivos}` dentro de `pickFolder()` (mesma varredura de A1.3).
  → ✔ Concluído quando: `self._import_paths` tem uma entrada por arquivo CNC da pasta escolhida, com `Path` como valor.
  → ✖ Se falhar: conferir que as chaves são o nome do arquivo (`p.name`) e os valores são `Path` válidos; reverter.
- **A1.5 — Retornar** `self.getState()` sem alterações quando o seletor for cancelado (string de pasta vazia), com `return` antecipado **antes** de qualquer escrita no estado.
  → ✔ Concluído quando: cancelar o diálogo deixa `importFolder`, `folder` e `programs` iguais ao que estavam antes.
  → ✖ Se falhar: garantir o `return` antecipado (não limpar a área ao cancelar).
- **A1.6 — Criar** o método `importPrograms(self, ids_json: str) -> str` decorado com `@Slot(str, result=str)`.
  → ✔ Concluído quando: o método existe na classe com esse decorador.
  → ✖ Se falhar: sem o decorador `@Slot(str, result=str)` o método não cruza a ponte para o JS — conferir o decorador e a assinatura.
- **A1.7 `[CRÍTICO]` — Implementar** o corpo de `importPrograms`: fazer `ids = json.loads(ids_json)`; para cada `id` em `ids` que esteja em `self._import_paths` e **não** esteja já em `self._paths`: mover `self._paths[id] = self._import_paths[id]` e fazer `self._state["programs"].append(_program_from_path(self._import_paths[id]))`. Depende de: A1.6.
  → ✔ Concluído quando: chamar `importPrograms('["A","B"]')` (com A e B em `_import_paths`) deixa `programs` com A e B e `_paths` com os dois caminhos; repetir a chamada não duplica.
  → ✖ Se falhar: **validar isolado pelo teste A3.2 antes de ligar no frontend**; se duplicar ou perder programas, reverter e refazer.
- **A1.8 — Chamar** `self._rebuild_derived()` e **retornar** `self.getState()` ao fim de `importPrograms`.
  → ✔ Concluído quando: o método termina devolvendo o JSON do estado com os novos programas.
  → ✖ Se falhar: se `_rebuild_derived()` levantar erro sem edições, tratar o caso vazio; garantir o `return self.getState()`.

### Passos atômicos — frontend (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`)
- **A1.9 — Substituir**, dentro de `window.FlowNC.render`, a linha que hoje deriva `rememberedFolder` de `FOLDER.programs` por: se `state.importFolder` existir, `rememberedFolder = state.importFolder`. Depende de: A1.3.
  → ✔ Concluído quando: após `pickFolder`, `rememberedFolder.programs` reflete a pasta escolhida (e não a lista fixa de demonstração).
  → ✖ Se falhar: inspecionar erro no console do WebEngine; manter o `FOLDER` da demonstração como fallback para não quebrar a tela.
- **A1.10 — Reescrever** o ramo com bridge de `openImporter()` para que, no callback de `b.pickFolder`, ele: (1) chame `window.FlowNC.render(estado)`; (2) se `estado.importFolder.programs.length > 0`, faça `panelMode='import'`, `importSel={}`, `setPanelMode()`, defina `sp-title`="Importar de pasta" e `sp-sub`=caminho da pasta, e chame `openPanelShell()`. Depende de: A1.3, A1.9.
  → ✔ Concluído quando: escolher uma pasta com CNC abre a gaveta lateral no modo importar, com título "Importar de pasta".
  → ✖ Se falhar: conferir os ids dos elementos (`side-panel`, `mode-import`, `sp-title`, `sp-sub`); reverter só esse trecho do JS.
- **A1.11 — Chamar** `renderImporter()` dentro desse mesmo callback (após `setPanelMode()`).
  → ✔ Concluído quando: a gaveta mostra a lista de arquivos da pasta escolhida.
  → ✖ Se falhar (lista vazia): confirmar que A1.9 populou `rememberedFolder` antes de chamar `renderImporter()`.
- **A1.12 — Mostrar** `toast('Nenhum programa CNC nessa pasta')` quando `estado.importFolder.programs.length === 0`, e nesse caso **não** abrir a gaveta.
  → ✔ Concluído quando: escolher uma pasta sem CNC exibe o aviso e a gaveta não abre vazia.
  → ✖ Se falhar: conferir a condição `=== 0` no callback.
- **A1.13 — Alterar** `renderImporter()` para ler a lista de `(rememberedFolder||FOLDER).programs` (hoje lê `FOLDER.programs`).
  → ✔ Concluído quando: a lista da gaveta usa os dados reais quando há bridge e continua usando `FOLDER` na demonstração.
  → ✖ Se falhar: **manter o `||FOLDER`** para a versão de demonstração continuar funcionando sem bridge.
- **A1.14 — Alterar** `addImportedToWorkspace()` para ler a lista de `(rememberedFolder||FOLDER).programs` (hoje lê `FOLDER.programs`).
  → ✔ Concluído quando: a importação usa os dados reais quando há bridge.
  → ✖ Se falhar: manter o `||FOLDER`; reverter o trecho se a importação demo quebrar.
- **A1.15 — Adicionar** no início de `addImportedToWorkspace()`, quando houver bridge (`_bridge()` com `importPrograms`): chamar `b.importPrograms(JSON.stringify(ids), s=>{ window.FlowNC.render(JSON.parse(s)); closePanel(); toast(...); })` e `return` (não cair no caminho de demonstração). `ids = Object.keys(importSel)`. Depende de: A1.6, A1.7.
  → ✔ Concluído quando: marcar arquivos e clicar "Adicionar à área de trabalho" adiciona só os marcados à área e fecha a gaveta.
  → ✖ Se falhar (nada é adicionado): conferir que o nome do método bate com o da bridge (`importPrograms`) e que os ids vão como JSON (`JSON.stringify`).
- **A1.16 — Alterar** o ramo com bridge de `repickFolder()` ("Trocar pasta…" dentro da gaveta) para reusar o mesmo fluxo de `openImporter()` (chamar `openImporter()`), de modo que escolher outra pasta atualize a lista da gaveta. Depende de: A1.10.
  → ✔ Concluído quando: dentro da gaveta, clicar "Trocar pasta…" abre o seletor e mostra a nova lista na própria gaveta.
  → ✖ Se falhar: reverter; garantir que `repickFolder` não joga arquivos direto na área.

**Critério de conclusão do Ajuste 1 (mensurável):** escolher uma pasta com vários CNC, ver os arquivos na gaveta, marcar 2, clicar "Adicionar à área de trabalho" e **somente esses 2** aparecerem na área de trabalho.

---

## Ajuste 2 — botão para excluir programa da área de trabalho

**Como está hoje:** cada linha só tem o botão "Editar" (`.btn-edit`, dentro da coluna `.act` montada em `renderFiles()`).
**Como deve ficar:** cada linha ganha um botão **"✕"** que remove o programa **só da área de trabalho** (arquivo intacto no disco).

### Passos atômicos — frontend (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`)
- **A2.1 — Adicionar** dentro da coluna `.act` em `renderFiles()`, ao lado do `.btn-edit`, um `<button class="btn-del" title="Remover da área de trabalho" onclick="removeProgramFromWorkspace(${fi})">` contendo o SVG de "X" já usado no `.btn-close` (`<svg viewBox="0 0 14 14"><path d="M2 2l10 10M12 2L2 12"/></svg>`).
  → ✔ Concluído quando: cada linha da área de trabalho mostra 2 botões (Editar e ✕).
  → ✖ Se falhar (layout da linha quebra): reverter `renderFiles()` e refazer só a montagem da coluna `.act`.
- **A2.2 — Criar** a função JS `removeProgramFromWorkspace(fi)` que, quando houver bridge (`_bridge()` com `removeProgram`), chama `b.removeProgram(files[fi].id, _applyState)` e dá `return`. (A função `removeProgram` **já existe** na bridge — ver "Reuso"; não criar no Python.)
  → ✔ Concluído quando: a função existe e o botão ✕ remove o programa da área no app real (a tela atualiza via `_applyState`).
  → ✖ Se falhar (nada acontece ao clicar): conferir que o nome no `onclick` é idêntico ao da função.
- **A2.3 — Adicionar** o caminho sem-bridge em `removeProgramFromWorkspace(fi)`: `files.splice(fi,1); refreshEmpty(); renderFiles(); updateStats();`.
  → ✔ Concluído quando: na versão de demonstração (sem bridge) o ✕ também remove a linha.
  → ✖ Se falhar: reverter; risco baixo.
- **A2.4 — Mostrar** `toast('Programa removido da área')` ao remover (nos dois caminhos).
  → ✔ Concluído quando: clicar ✕ exibe a mensagem.
  → ✖ Se falhar: trivial — conferir a chamada `toast(...)`.
- **A2.5 — Alterar** a regra CSS de `.act` para `display:flex; align-items:center; gap:6px;`.
  → ✔ Concluído quando: os 2 botões ficam lado a lado sem se sobrepor.
  → ✖ Se falhar (botões sobrepostos/desalinhados): reverter a regra e ajustar `gap`/largura da coluna.
- **A2.6 — Criar** a classe CSS `.btn-del` copiando as propriedades da regra `.btn-edit` existente e adicionando `.btn-del:hover{ color:var(--warn); border-color:var(--warn); }` (o token `--warn` já existe no contrato).
  → ✔ Concluído quando: o botão ✕ tem o mesmo tamanho/forma do Editar e fica com a cor de aviso ao passar o mouse.
  → ✖ Se falhar: usar o token `--warn` do Design System; **não inventar cor** (fidelidade ao DS).

**Critério de conclusão do Ajuste 2 (mensurável):** clicar o "✕" de uma linha tira o programa da área de trabalho e o arquivo correspondente **continua existindo** na pasta do disco.

---

## Teste automático novo (`flownc/tests/test_web_bridge.py`)
- **A3.1 — Criar** o arquivo `flownc/tests/test_web_bridge.py` que importa `FlowNCBridge` de `ui.web_bridge` (seguir o padrão de import/`sys.path` dos testes vizinhos em `flownc/tests/`).
  → ✔ Concluído quando: o arquivo existe e `pytest` o coleta sem erro de import.
  → ✖ Se falhar (erro de import): ajustar o import e o `conftest`/`sys.path` no padrão dos testes existentes.
- **A3.2 — Escrever** `test_import_programs_move_so_os_marcados`: instanciar `FlowNCBridge`, preencher `bridge._import_paths` com 2 `Path` fictícios (ex.: via `tmp_path`) e o `state["importFolder"]`, chamar `bridge.importPrograms('["A.nc"]')` e afirmar que só `A.nc` entrou em `state["programs"]` e em `_paths`. **Não chamar `pickFolder`** (evita abrir o `QFileDialog`).
  → ✔ Concluído quando: o teste passa.
  → ✖ Se falhar: revisar A1.7; o teste injeta estado direto, sem diálogo nativo.
- **A3.3 — Escrever** `test_remove_program_sai_da_area`: instanciar a bridge, colocar 1 programa em `state["programs"]` e em `_paths`, chamar `bridge.removeProgram(id)` e afirmar que o id saiu de `state["programs"]` e de `_paths`.
  → ✔ Concluído quando: o teste passa.
  → ✖ Se falhar: conferir que `removeProgram` limpa as duas estruturas; ajustar o teste ou corrigir a bridge.

## Verificação de ponta a ponta (rodar a partir da pasta `flownc/`)
- **V.1 `[CRÍTICO]` — Rodar** `.venv\Scripts\python.exe -m pytest`.
  → ✔ Concluído quando: termina com código 0, zero regressões (nº de testes ≥ o anterior + os 2 novos).
  → ✖ Se falhar: **barreira de qualidade — não declarar pronto**. Corrigir até verde; se a regressão não for trivial, `git restore .` e refazer em fatias menores.
- **V.2 — Rodar** `.venv\Scripts\python.exe -m ruff check .`.
  → ✔ Concluído quando: termina com código 0.
  → ✖ Se falhar: `ruff check . --fix` para o trivial; o resto corrigir à mão.
- **V.3 — Rodar** `.venv\Scripts\python.exe -m mypy` (alvo `core`, conforme `pyproject.toml`; não passar caminho à mão).
  → ✔ Concluído quando: termina com código 0.
  → ✖ Se falhar: corrigir tipos no escopo `core`; não suprimir em massa.
- **V.4 — Abrir** o app com `.venv\Scripts\python.exe main.py` (sem setar `FLOWNC_WEB_UI`, para abrir a Web UI padrão).
  → ✔ Concluído quando: a janela abre na Web UI sem erro.
  → ✖ Se falhar: ler a caixa de erro (excepthook do `main.py`) e corrigir **antes** do teste manual.
- **V.5 — Testar** manualmente o Ajuste 1 (escolher pasta → gaveta → marcar 2 → só 2 na área).
  → ✔ Concluído quando: o "Critério de conclusão do Ajuste 1" é satisfeito.
  → ✖ Se falhar: reabrir os passos A1.x do trecho que falhou; não marcar concluído.
- **V.6 — Testar** manualmente o Ajuste 2 (✕ remove da área; conferir no Explorer do Windows que o arquivo continua na pasta).
  → ✔ Concluído quando: o "Critério de conclusão do Ajuste 2" é satisfeito.
  → ✖ Se falhar: reabrir os passos A2.x; confirmar no disco que o arquivo removido continua existindo.
