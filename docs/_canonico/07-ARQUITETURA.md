# ARQUITETURA — FlowNC (detalhes técnicos)

> Detalhe técnico de estrutura/pastas/módulos. Não é contexto de produto — o agente abre isto só quando a tarefa for sobre código/estrutura. Contexto do produto: `docs/_canonico/02-CONTEXTO-FLOWNC.md`.

## Estrutura de pastas
- `flownc/core/` — lógica estável:
  - `inplace_save.py` — gravação atômica + conferência dupla SHA-256, sem backup.
  - `matcher.py` — borda CNC (`M8` ≠ `M80`, `T1` ≠ `T1.0`).
  - `rename_file.py` — renomeação segura de arquivo (duas fases, p/ troca circular).
  - `library_store.py`, `settings_store.py`, `file_handler.py`.
  - `verifier.py` — motor de verificação (`MUST_NOT_EXIST` + scan).
- `flownc/ui/` — interface. **A UI real é HTML rodando no QWebEngine** (não widgets Qt):
  - `web_shell.py` — janela `FlowNCWebShell` (`QMainWindow`): carrega o contrato HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` dentro de um `QWebEngineView` e registra a ponte no `QWebChannel`. **É o que o app abre por padrão.**
  - `web_bridge.py` — **a ponte** `FlowNCBridge` (`QObject`): expõe ao JavaScript, via `@Slot`, os métodos que rodam a lógica real (escolher pasta, importar, montar edição, conferir, publicar, verificar, editar G-code). Ver "Contrato da ponte" abaixo.
  - `lote_scan.py` — varredura em cadeia (aplica as edições do lote a cada programa); usada pela ponte.
  - **Fallback Qt (legado, em remoção no Gate 7):** a UI antiga em widgets, acessível só com `FLOWNC_WEB_UI=0` (ver `main.py`). Mantida só como rede de segurança e coberta por testes de fumaça; **não recebe novas features**. Inclui `main_window.py` (`QStackedWidget`), `theme.py`+`style.qss`, `icons.py`, `editor_panel.py`, `components/` (`rail.py`, `top_bar.py`, `compositor_v4.py`, `program_list_v4.py`, `code_combo.py`), `screens/` (`lote/editor/codigos/historico`), `modals/`. Toda evolução de UI vai para o HTML + a ponte.
> **Status da migração "HTML contrato como UI real":** estratégia **concluída** (Gates 0–6 — o app já roda o HTML no QWebEngine). Falta só o **Gate 7** = remover o fallback Qt acima. O plano original foi arquivado em `_arquivo/2026-06-30/html-ui-real/` (não é mais frente de trabalho ativa; não confundir com os 9 itens da refatoração viva).

- `docs/_canonico/` — contratos protegidos. O **contrato visual** é o mockup `01-PAINEL-CONTRATO-VISUAL.html`; tokens/componentes em `03-DESIGN-SYSTEM.html`. Material visual anterior vive em `_descarte/` e não é contrato (ver CONTEXTO §12).
- `docs/` — documentação (contexto, guias, referência).
- `openspec/` — fluxo spec-driven (propose → apply → archive).

## Stack
- Python 3.11+, PySide6 (Qt), desktop Windows + CLI auxiliar.
- **UI real renderizada em QWebEngine** (Chromium do Qt) a partir do contrato HTML; ponte UI↔Python via `QWebChannel`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe` (onedir, portátil, offline).
- Fontes IBM Plex Sans/Mono embutidas localmente.
- Verificação: venv `flownc/.venv` (PySide6 6.11.1).

## Contrato da ponte (UI HTML ↔ Python)

> A tela (HTML/CSS/JS) e o backend (Python) conversam por uma ponte `QWebChannel`. O objeto Python é registrado como `flowNCBridge`; o JS o acessa via `window.FlowNC.bridge`. Em desenvolvimento, `web_shell.py` resolve o caminho do HTML a partir da raiz do repo; no EXE, o HTML é empacotado junto (ver `FlowNC.spec`).

### Fluxo
`clique no HTML → JS chama window.FlowNC.bridge.<método>(args, callback) → Python executa e devolve o estado JSON → JS chama window.FlowNC.render(estado) e redesenha a tela.` Todo método devolve o **estado completo** (string JSON); a tela é função do estado.

### Estado JSON (o que a ponte devolve)
| Campo | O que é |
|-------|---------|
| `screen` | tela ativa (`lote`/`editor`/`verify`/`dash`) |
| `folder` | pasta lembrada (origem dos programas) |
| `importFolder` | candidatos da gaveta de importação (antes de entrar na área) |
| `programs` | programas na área de trabalho (`id`, `name`, `path`, `mod`, `size`, `chips`, `execucao`); cada chip tem `status` (5 situações) + `conflict` derivado |
| `selectedProgramIds` | ids marcados (escopo de edição e de verificação, compartilhado) |
| `edits` | edições do lote (resumo: `id`, tipo, `label`, `status`) |
| `summary` | contadores reais (`programsWithEdits`, `plannedEdits`, `warnings`) |
| `modal` | modal ativo (confirmação/progresso/relatório) ou `null` |
| `verify` | resultado do verificador (tabela código × programa), quando aplicável |

### Métodos expostos (`@Slot`)
| Método | Faz |
|--------|-----|
| `getState()` | devolve o estado JSON atual |
| `ping()` | teste de saúde da ponte |
| `pickFolder()` | abre seletor de pasta; preenche a gaveta de importação (não mexe na área) |
| `addPrograms()` | abre seletor de arquivos; adiciona direto à área |
| `importPrograms(ids)` | move da gaveta para a área só os marcados |
| `selectProgram(id, on)` | marca/desmarca um programa |
| `removeProgram(id)` | tira o programa da área (não apaga do disco) |
| `createEdit(payload)` | monta uma edição (sub/ins/ren/rem) e valida |
| `removeEdit(id)` | remove uma edição de todos os programas |
| `removeProgramEdit(pid, eid)` | remove a edição de um programa só |
| `openEditor(id)` | lê o arquivo e abre o editor lateral de G-code |
| `saveEditor(id, conteúdo)` | grava o G-code in-place (atômico + SHA-256) |
| `runCheck()` | conferência (simula a publicação, **não grava**) |
| `publish()` | publica de verdade (grava + renomeia em 2 fases) |
| `runVerify(codes)` | verificador em lote (conta presença de códigos) |
| `undoLastSave()` | reservado (ainda não implementado) |

> A lógica de negócio mora na ponte + `core/` (funções puras); o HTML só desenha e coleta cliques. Regra de comportamento detalhada: `09-GUIA-INTERACOES.md`.

## Contrato de domínio CNC (parsing/IO) — testável

> Contrato que o `core/` deve honrar (`matcher.py`, `inplace_save.py`, `verifier.py`, `rename_file.py`, `lote_scan.py`). Tudo aqui vira teste. Espelho de referência consolidado: documento canônico FLOWNC-CANON-001 (mantido fora do repo).

### Modelo do arquivo CNC
- Programa = texto plano em blocos (linhas).
- Bloco = número de bloco opcional (`N…`) + zero ou mais palavras + comentário opcional.
- Palavra = endereço (letra A–Z) + valor (sinal/decimal opcionais). Ex.: `G01`, `X-12.5`, `S2000`, `M09`.

### Tokenização e borda CNC (onde mais nasce bug)
- Match por **palavra completa** (endereço+valor como unidade): `M09` não casa em `M091`; `M8` ≠ `M80`; `T1` ≠ `T10`; `M8` ≠ `T1.0`.
- Zeros à esquerda: distintos por padrão (`M9` ≠ `M09`), match literal; normalização é opção futura.
- Decimais: `G1` ≠ `G1.0` em texto literal.
- Múltiplas palavras na linha (`G01 X10 Y20 M09`): a edição atinge só a palavra alvo.
- Comentários: por padrão busca/edição **não** altera texto dentro de comentário (`( … )`), salvo opção explícita.

### Encoding, EOL e BOM
- Detectar encoding na leitura (ASCII/ISO-8859-1/UTF-8) e preservar; normalização só explícita.
- Detectar e preservar EOL (`CRLF`/`LF`/`CR`).
- BOM tratado explicitamente (BOM indevido pode quebrar o leitor do controlador).

### Extensões reconhecidas
`.nc .tap .cnc .eia .iso .min .mpf .spf .h .gcode .txt` **e arquivos sem extensão** (a ausência não impede processar). Lista configurável.

### Dialetos
- MVP: **Fanuc/ISO** pleno (comentário `( … )`, marcador `%` início/fim — preservar, não confundir com conteúdo editável).
- Engine parametrizável por dialeto (Siemens `;`, etc.) sem reescrever o núcleo.

> **Requisito arquitetural acrescentado em 04/08/2026 — agnosticismo de fabricante.** "Parametrizável" acima é capacidade **interna** de código: o núcleo aceita outro dialeto sem reescrita. Isso **não basta**. Um código e sua função não são os mesmos entre fabricantes, e o usuário precisa poder **ajustar a saída** onde a sintaxe divergir — sem depender de release do FlowNC.
>
> **Contrato:** toda função que **gere** ou **interprete** código expõe seu formato como **dado editável pelo usuário**, não como constante compilada. Formato fixo é **impeditivo total** para usuários de outro comando, não limitação menor (`14-ROTINA-REAL-DO-OPERADOR.md` §7.7).
>
> **Onde isso mora:** o perfil isolado por máquina (`12-FUNCOES-DO-SISTEMA.md` #10) é o lugar natural para guardar o formato de saída ativo. Ainda **não há contrato de dados** para isso — lacuna aberta.

### Gravação atômica e verificada (sem backup)
`ler → editar em memória → hash do conteúdo pretendido → escrever .tmp → fsync → renomear sobre o original → reler e conferir SHA-256`. **Sem backup** (fonte de verdade = PC do programador). Divergência/falha mantém o original e reporta por arquivo (falha parcial nunca silenciada).

### Estados da alteração (5 situações — ITEM-13, decisão 02/07/2026)
Enum único `StatusAlteracao` em `flownc/core/models.py` (`pendente/aplicada/nao_encontrada/conflito/orfa`). Fonte única de render dos itens 1/3/5/12. "Rascunho" descartado (no FlowNC a alteração só entra completa).

| `status` | Significado | Sinal | Publica? |
|----------|-------------|-------|----------|
| `pendente` | montei, ainda não executei | chip na cor do tipo | ✅ |
| `aplicada` | executou e deu certo | chip verde ✓ | — (já feita) |
| `nao_encontrada` | código ausente naquele programa | aviso ⚠ âmbar | ✅ (0 ocorrência) |
| `conflito` | mesmo código com destinos divergentes no mesmo programa | aviso ⚠ vermelho | ❌ bloqueia |
| `orfa` | alteração sem programa marcado | aviso ⚠ âmbar | ❌ bloqueia |

Mapeamento com a lista antiga: `Válida→pendente`, `Órfã→orfa`, `Conflito→conflito`; acrescidos `aplicada` e `nao_encontrada` (execução). **Retrocompat:** o sinal legado `conflict:bool` é derivado de `status` (`true` para `nao_encontrada/conflito/orfa`), preservando o render atual. **Execução por programa:** `execucao = {aplicadas, total, quando} | null`, preenchido por `publish`.

### Quatro dimensões ortogonais de estado (ITEM-11, decisão 02/07/2026)
A tela de Lote carrega quatro informações de estado ao mesmo tempo. Elas são **ortogonais** — cada uma muda independente das outras e nenhum indicador representa mais de uma:

| Dimensão | Fonte de verdade | Indicador |
|----------|------------------|-----------|
| **Seleção** | `selectedProgramIds` (só UI) — `web_bridge.py:78` | checkbox + highlight `.exprow.sel` |
| **Alterações** | derivado de `chips.length` (vazio/possui) | chips na linha |
| **Execução** | `programs[].execucao = {aplicadas, total, quando} \| null` (domínio) | ✓ / spinner (só-visual) / `n de m ✓` (derivado) |
| **Validação** | `chips[].status` por alteração (domínio, ver tabela acima) | ⚠ por alteração |

**Regras firmadas:**
- **"Possui avisos?" no nível do programa é sempre derivado** — contagem na hora dos `status` de atenção (`nao_encontrada`/`conflito`/`orfa`); **nunca** um campo armazenado. `summary.warnings` (`_recompute_summary`) segue essa regra. Guardar um agregado criaria segunda fonte de verdade (proibido).
- **"Executando" é transição só-visual** — o `publish` é síncrono no backend (quando retorna, já gravou); a barra enchendo/spinner é efeito visual mantido no JS para percepção de progresso. Não há estado `executando` no domínio.
- **"Parcial" é derivado** — `execucao.aplicadas < execucao.total`; sem enum/campo dedicado.
- **Exceção intencional:** desmarcar um programa remove-o do escopo das alterações (`selectProgram`) — consequência de domínio (alteração sem programa vira `orfa`), não um indicador servindo a duas dimensões.

### Máquina de estado do lote (cadeia de alterações)
```
[Configurando] --(toda alteração válida)--> [Conferível]
[Conferível]   --(usuário confere)-------->  [Conferido]
[Conferido]    --(usuário edita algo)----->  [Configurando]   (invalida a conferência)
[Conferido]    --(usuário confirma)------->  [Publicando]
[Publicando]   --(sucesso)---------------->  [Publicado]
[Publicando]   --(falha parcial)---------->  [Erro] (relatório por arquivo)
qualquer estado --(órfã/conflito)--------->  publicação BLOQUEADA
```
Invariante: sair de "Conferido" por edição **sempre** invalida a conferência — não se publica o que não foi conferido naquele estado (conferência = publicação).

> **Escopo desta máquina de estado (esclarecido em 04/08/2026).** Ela descreve **um** caminho do trabalho — o de edição em lote (caminhos **D**, **E** e **F** de `14` §2.2). Não é o modelo do trabalho inteiro.
>
> O trabalho real **não é linear**: são seis caminhos disparados por evento, e três deles **não passam por esta cadeia**:
> - **A (nada a fazer)** — o caso mais comum. Não entra em `Configurando` nem termina em `Publicado`.
> - **B (correção pontual)** — edição direta de um programa no Editor 2D, com gravação imediata; não monta lote.
> - **C (conferência dirigida)** — só leitura. Termina sem publicar nada, e é um resultado **legítimo**, não um fluxo abandonado.
>
> **Consequência de projeto:** nenhum estado global de aplicação pode assumir que o usuário está a caminho de publicar. Telemetria, avisos de "trabalho não concluído" e estados vazios que empurram para importar/editar precisam tolerar os caminhos A, B e C como conclusões normais.

### Edge cases (comportamento esperado)
| ID | Situação | Comportamento |
|----|----------|---------------|
| EC-01 | somente-leitura / sem permissão | pular, reportar por arquivo, não abortar o lote |
| EC-02 | arquivo travado por outro processo | falha de gravação; original intacto |
| EC-03 | arquivo vazio (0 byte) | válido; 0 ocorrência; sem erro |
| EC-04 | programa enorme (MB) | sem travar UI; sem estourar memória |
| EC-05 | encoding/bytes inválidos | avisar, fallback de leitura, nunca corromper |
| EC-06 | código alvo inexistente | 0 ocorrência; arquivo não tocado |
| EC-07 | substituição sem mudança real | não grava (sem mudança = sem escrita) |
| EC-08 | rename gera colisão | bloquear tudo-ou-nada antes de mover |
| EC-09 | conflito de destinos | bloquear publicação, apontar alteração/código |
| EC-10 | sem espaço / falha no rename | abortar aquele arquivo, remover `.tmp`, manter original |
| EC-11 | SHA-256 falha após gravar | falha daquele arquivo; manter original; reportar |
| EC-12 | alteração externa no editor | avisar e oferecer recarregar |

### Rastreabilidade (regra → módulo)
- Conferir/Publicar idênticos (mesma engine): `lote_scan.py` + `inplace_save.py`.
- Borda CNC: `matcher.py`. · Remover = trocar por vazio + colapso de linha vazia.
- Renomear isolado (só nome, extensão preservada), tudo-ou-nada: `rename_file.py`.
- Verificação reusa o motor do core: `verifier.py`. · Vigia de alteração externa: `editor_panel.py`.
- **Dívida:** o Histórico deve persistir entre sessões (hoje vive só em memória).
