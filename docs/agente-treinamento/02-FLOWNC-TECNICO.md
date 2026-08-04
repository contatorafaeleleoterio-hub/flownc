# FlowNC — Treinamento do Agente (Documento 2 de 2 — Técnico)

> **Leia `01-FLOWNC-ESSENCIAL.md` antes deste.** Este documento cobre exclusivamente os detalhes técnicos: stack, estrutura de pastas, contrato da ponte UI↔Python, domínio CNC e como rodar o app.

---

## 1. Stack técnica

| Componente | Tecnologia |
|------------|------------|
| **Linguagem** | Python 3.11+ |
| **GUI** | PySide6 (Qt) — mas a UI real é HTML |
| **UI real** | HTML/CSS/JS carregado em `QWebEngineView` |
| **Ponte UI↔Python** | `QWebChannel` (`flowNCBridge`) |
| **Build** | PyInstaller → `flownc/dist/FlowNC/FlowNC.exe` (onedir, portátil) |
| **Fontes** | IBM Plex Sans + Mono — embutidas localmente |
| **Testes** | pytest — venv `flownc/.venv` (PySide6 6.11.1) |
| **Lint/tipos** | ruff + mypy |
| **Editor G-code** | CodeMirror 6 (MIT, offline, bundlado) |

---

## 2. Estrutura de pastas (o essencial)

```
Sistema_verificador_codigos_cnc/
├── flownc/                     ← App Python
│   ├── main.py                 ← Entrypoint; abre web_shell.py por padrão
│   ├── core/
│   │   ├── inplace_save.py     ← Gravação atômica + SHA-256
│   │   ├── matcher.py          ← Borda CNC (M8 ≠ M80)
│   │   ├── rename_file.py      ← Renomeação segura (duas fases)
│   │   ├── library_store.py    ← CRUD de snippets/biblioteca
│   │   ├── verifier.py         ← Motor de verificação
│   │   └── models.py           ← StatusAlteracao enum
│   ├── ui/
│   │   ├── web_shell.py        ← QMainWindow que carrega o HTML
│   │   ├── web_bridge.py       ← FlowNCBridge (@Slot — lógica real)
│   │   ├── lote_scan.py        ← Varredura em cadeia do lote
│   │   └── [fallback Qt legado — em remoção no Gate 7]
│   └── FlowNC.spec             ← PyInstaller spec
│
├── docs/
│   └── _canonico/              ← Contratos protegidos (não mudar sem autorização)
│       ├── 01-PAINEL-CONTRATO-VISUAL.html  ★ A UI executável real
│       ├── 02-CONTEXTO-FLOWNC.md           ★ Fonte de verdade única
│       ├── 03-DESIGN-SYSTEM.html           Tokens HTML (fonte)
│       ├── 04-DESIGN-SYSTEM.md             DS escrito (derivado)
│       ├── 05-MAPA-ELEMENTOS.md            Mapa de elementos UI
│       ├── 06-PRD.md                       O quê o produto faz
│       ├── 07-ARQUITETURA.md               Técnico: pastas/módulos/ponte
│       ├── 08-DECISOES.md                  Decisões vinculantes numeradas
│       └── 09-GUIA-INTERACOES.md           Comportamentos/interações
│
├── data/
│   └── maquinas/<slug>/        ← Perfil isolado por máquina
│       └── library.json        ← Snippets/biblioteca da máquina
│
├── _sessao/                    ← Mesa de trabalho (arquivos temporários)
│   └── entrega.html            ← Painel de entrega interativo
│
├── PLAN.md                     ← Plano ativo
├── HANDOFF.md                  ← Estado entre sessões
└── CONTRIBUTING.md             ← Como rodar / comandos
```

---

## 3. Como a UI funciona (arquitetura central)

```
HTML (01-PAINEL-CONTRATO-VISUAL.html)
    ↓ carregado por
web_shell.py → QWebEngineView → QWebChannel
    ↓ expõe
web_bridge.py (FlowNCBridge) → @Slot Python
    ↓ retorna
Estado JSON completo → JS chama window.FlowNC.render(estado) → redesenha
```

**Regra:** toda ação do usuário chama um `@Slot` Python que devolve o **estado completo** em JSON. A tela é função do estado — nunca armazena estado próprio duplicado.

### Como mudar a UI

1. Editar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (é a UI real)
2. Se precisar de nova lógica Python → adicionar `@Slot` em `web_bridge.py`
3. **Nunca** editar `flownc/ui/style.qss` ou a UI Qt legada para funcionalidades novas

---

## 4. Contrato da ponte — Estado JSON

| Campo | O que é |
|-------|---------|
| `screen` | Tela ativa (`lote` / `editor` / `verify` / `dash`) |
| `folder` | Pasta lembrada (origem dos programas) |
| `importFolder` | Candidatos da gaveta de importação |
| `programs` | Programas na área (`id`, `name`, `path`, `mod`, `size`, `chips`, `execucao`) |
| `selectedProgramIds` | IDs marcados (escopo compartilhado de edição e verificação) |
| `edits` | Edições do lote (`id`, tipo, `label`, `status`) |
| `summary` | Contadores reais (`programsWithEdits`, `plannedEdits`, `warnings`) |
| `modal` | Modal ativo ou `null` |
| `verify` | Resultado do verificador (tabela código × programa) |

---

## 5. Contrato da ponte — Métodos `@Slot`

| Método | Faz |
|--------|-----|
| `getState()` | Devolve o estado JSON atual |
| `ping()` | Teste de saúde da ponte |
| `pickFolder()` | Abre seletor de pasta; preenche gaveta de importação |
| `addPrograms()` | Abre seletor de arquivos; adiciona direto à área |
| `importPrograms(ids)` | Move da gaveta para a área os marcados |
| `selectProgram(id, on)` | Marca/desmarca um programa |
| `removeProgram(id)` | Tira o programa da área (não apaga do disco) |
| `createEdit(payload)` | Monta uma edição (sub/ins/ren/rem) e valida |
| `removeEdit(id)` | Remove uma edição de todos os programas |
| `removeProgramEdit(pid, eid)` | Remove a edição de um programa só |
| `openEditor(id)` | Lê o arquivo e abre o editor lateral de G-code |
| `saveEditor(id, conteudo)` | Grava in-place (atômico + SHA-256) |
| `runCheck()` | Conferência (simula a publicação, **não grava**) |
| `publish()` | Publica de verdade (grava + renomeia em 2 fases) |
| `runVerify(codes)` | Verificador em lote (presença de códigos) |

---

## 6. Domínio CNC — regras do `core/`

### Modelo do arquivo CNC
- **Programa** = texto plano em blocos (linhas)
- **Bloco** = número de bloco opcional (`N…`) + palavras + comentário opcional
- **Palavra** = endereço (A–Z) + valor (sinal/decimal opcionais) → ex.: `G01`, `X-12.5`, `S2000`

### Matcher (borda CNC)
- Match por **palavra completa** (endereço+valor como unidade)
- `M09` não casa em `M091`; `M8` ≠ `M80`; `T1` ≠ `T10`; `M8` ≠ `T1.0`
- Zeros à esquerda: `M9` ≠ `M09` (match literal)
- Decimais: `G1` ≠ `G1.0`
- Comentários (`( … )`) não são editados por padrão

### Encoding / EOL / BOM
- Detectar e preservar encoding (ASCII / ISO-8859-1 / UTF-8)
- Detectar e preservar EOL (CRLF / LF / CR)
- BOM tratado explicitamente (BOM indevido pode quebrar o controlador)

### Extensões reconhecidas
`.nc .tap .cnc .eia .iso .min .mpf .spf .h .gcode .txt` + **arquivos sem extensão**

### Dialeto MVP
**Fanuc/ISO** pleno — comentário `( … )`, marcador `%` início/fim (preservar, não editar)

### Gravação atômica (sem backup)
```
ler → editar em memória → hash pretendido → escrever .tmp → fsync
→ renomear sobre o original → reler e conferir SHA-256
```
Falha mantém o original; falha parcial nunca é silenciada.

---

## 7. Máquina de estado do lote

```
[Configurando] --(alteração válida)----> [Conferível]
[Conferível]   --(usuário confere)-----> [Conferido]
[Conferido]    --(edita algo)----------> [Configurando]   ← invalida conferência
[Conferido]    --(confirma)-----------> [Publicando]
[Publicando]   --(sucesso)------------> [Publicado]
[Publicando]   --(falha parcial)-------> [Erro] (relatório por arquivo)
qualquer       --(órfã/conflito)-------> publicação BLOQUEADA
```

**Invariante:** sair de "Conferido" por edição **sempre** invalida — não se publica o que não foi conferido naquele estado.

---

## 8. Edge cases (comportamento esperado)

| ID | Situação | Comportamento |
|----|----------|---------------|
| EC-01 | Somente-leitura / sem permissão | Pular, reportar por arquivo, não abortar o lote |
| EC-02 | Arquivo travado por outro processo | Falha de gravação; original intacto |
| EC-03 | Arquivo vazio (0 byte) | Válido; 0 ocorrência; sem erro |
| EC-04 | Programa enorme (MB) | Sem travar UI; sem estourar memória |
| EC-05 | Encoding inválido | Avisar, fallback de leitura, nunca corromper |
| EC-06 | Código alvo inexistente | 0 ocorrência; arquivo não tocado |
| EC-07 | Substituição sem mudança real | Não grava |
| EC-08 | Rename gera colisão | Bloquear tudo-ou-nada antes de mover |
| EC-09 | Conflito de destinos | Bloquear publicação, apontar alteração/código |
| EC-10 | Sem espaço / falha no rename | Abortar arquivo, remover `.tmp`, manter original |
| EC-11 | SHA-256 falha após gravar | Falha do arquivo; manter original; reportar |
| EC-12 | Alteração externa no editor | Avisar e oferecer recarregar |

---

## 9. Perfis de máquina (seletor)

- Cada máquina = diretório `data/maquinas/<slug>/` com `library.json` próprio
- Troca de máquina bloqueada se houver lote/programas em edição pendente
- CRUD de snippets persiste em `library.json` da máquina ativa
- Dados legados globais em `data/` são migrados idempotentemente para `torno-nardini` no boot

---

## 10. Como rodar o app (desenvolvimento)

```powershell
# No diretório flownc/
& "flownc\.venv\Scripts\pythonw.exe" main.py
# ou com PYTHONPATH explícito:
$env:PYTHONPATH = "flownc"
& "flownc\.venv\Scripts\python.exe" main.py
```

**Para a UI legada Qt (fallback):**
```powershell
$env:FLOWNC_WEB_UI = "0"
& "flownc\.venv\Scripts\python.exe" main.py
```

**Para rodar testes:**
```powershell
& "flownc\.venv\Scripts\pytest.exe" flownc/tests/ -v
```

---

## 11. Caminhos de assets no HTML do contrato

- **Fontes IBM Plex:** `../../flownc/assets/fonts/` (relativo a `docs/_canonico/`)
- **Logo:** `../logo/` (relativo a `docs/_canonico/`)
- **No EXE empacotado:** `web_shell.py` localiza o HTML via `sys._MEIPASS`

> ⚠️ Usar `../flownc/...` está **errado** (aponta para `docs/flownc/`, inexistente). Caminho correto: `../../flownc/`.

---

## 12. Animações e acessibilidade

- Gaveta abre/fecha em **160 ms ease-out**
- A regra `@media(prefers-reduced-motion: reduce)` corta animações
- Com `HKCU\Control Panel\Desktop\WindowMetrics\MinAnimate=0` no Windows, o Chromium do QWebEngine apaga todas as animações — para desenvolvimento, garantir que a opção esteja ligada no Windows

---

## 13. Rastreabilidade — regra → módulo

| Regra | Módulo |
|-------|--------|
| Conferir/Publicar idênticos (mesma engine) | `lote_scan.py` + `inplace_save.py` |
| Borda CNC | `matcher.py` |
| Remover = trocar por vazio + colapso de linha | `lote_scan.py` |
| Renomear isolado, tudo-ou-nada | `rename_file.py` |
| Verificação | `verifier.py` |
| Vigia de alteração externa | `editor_panel.py` (fallback Qt) / evento no HTML |
| Estados da alteração | `models.py` (`StatusAlteracao`) |

---

## 14. Variáveis de ambiente relevantes

| Variável | Padrão | Efeito |
|----------|--------|--------|
| `FLOWNC_WEB_UI` | `1` | `0` = ativa UI Qt legada |
| `PYTHONPATH` | — | Deve incluir `flownc/` ao rodar scripts |
