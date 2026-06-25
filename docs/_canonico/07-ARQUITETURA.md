# ARQUITETURA — FlowNC (detalhes técnicos)

> Detalhe técnico de estrutura/pastas/módulos. Não é contexto de produto — o agente abre isto só quando a tarefa for sobre código/estrutura. Contexto do produto: `docs/_canonico/02-CONTEXTO-FLOWNC.md`.

## Estrutura de pastas
- `flownc/core/` — lógica estável:
  - `inplace_save.py` — gravação atômica + conferência dupla SHA-256, sem backup.
  - `matcher.py` — borda CNC (`M8` ≠ `M80`, `T1` ≠ `T1.0`).
  - `rename_file.py` — renomeação segura de arquivo (duas fases, p/ troca circular).
  - `library_store.py`, `settings_store.py`, `file_handler.py`.
  - `verifier.py` — motor de verificação (`MUST_NOT_EXIST` + scan).
- `flownc/ui/` — interface:
  - `main_window.py` — maestro: topo + rail + `QStackedWidget`.
  - `theme.py` + `style.qss` — paleta.
  - `icons.py` — ícones desenhados via QPainter.
  - `editor_panel.py` — motor de edição.
  - `lote_scan.py` — varredura em cadeia.
  - `components/`: `rail.py`, `top_bar.py`, `compositor_v4.py`, `program_list_v4.py`, `code_combo.py`.
  - `screens/`: `lote_screen.py`, `editor_screen.py`, `codigos_screen.py`, `historico_screen.py`.
  - `modals/`: `conferencia_modal.py`, `publicacao_modal.py`.
- `docs/_canonico/` — contratos protegidos. O **contrato visual** é o mockup `01-PAINEL-CONTRATO-VISUAL.html`; tokens/componentes em `03-DESIGN-SYSTEM.html`. Material visual anterior vive em `_descarte/` e não é contrato (ver CONTEXTO §12).
- `docs/` — documentação (contexto, guias, referência).
- `openspec/` — fluxo spec-driven (propose → apply → archive).

## Stack
- Python 3.11+, PySide6 (Qt), desktop Windows + CLI auxiliar.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe` (onedir, portátil, offline).
- Fontes IBM Plex Sans/Mono embutidas localmente.
- Verificação: venv `flownc/.venv` (PySide6 6.11.1).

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

### Gravação atômica e verificada (sem backup)
`ler → editar em memória → hash do conteúdo pretendido → escrever .tmp → fsync → renomear sobre o original → reler e conferir SHA-256`. **Sem backup** (fonte de verdade = PC do programador). Divergência/falha mantém o original e reporta por arquivo (falha parcial nunca silenciada).

### Estados da alteração
| Estado | Significado | Publica? |
|--------|-------------|----------|
| Rascunho | parâmetros incompletos | ❌ |
| Válida | parâmetros completos + escopo associado | ✅ |
| Órfã | sem programa no escopo | ❌ (bloqueia o lote) |
| Conflito | mesmo código com destinos divergentes no mesmo programa | ❌ (bloqueia o lote) |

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
