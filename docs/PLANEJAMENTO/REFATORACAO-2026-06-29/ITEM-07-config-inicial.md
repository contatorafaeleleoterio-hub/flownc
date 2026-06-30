# ITEM 07 — Configuração inicial do sistema

**Status:** pendente (plano revisado e completo) · **Tipo:** dados/backend · **Prioridade:** 7 · **Depende de:** — (coordena com ITEM 08: campo "comando" do perfil)
**Revisado em 2026-06-30** após auditoria de código (`machine_store.py`: seed/init 157-232, `create_machine` 93-154, fallbacks "torno-nardini" 15/72/78/172/176/225/231; `data_default/library.json` = **89 entradas já semeadas**; `_arquivo/2026-06-30/editor-2d/EDITOR-2D-BIBLIOTECA-FANUC.md` = semente milling do Editor 2D).

## Objetivo
Instalação nova já nasce com:
1. **Cinco máquinas padrão:** MAQ-01..MAQ-05 (ativa padrão = MAQ-01).
2. **Biblioteca de snippets já preenchida** em cada máquina (herda a semente compartilhada).

## Meta (critério de conclusão)
Em instalação limpa (sem `data/maquinas/index.json`): `list_machines()` retorna as 5 (`maq-01`..`maq-05`), `get_active_machine_id()=="maq-01"`, e cada pasta `data/maquinas/maq-0N/library.json` existe com as 89 entradas da semente. **Instalação existente (index.json presente) fica intacta** — nenhuma máquina removida, nenhum dado sobrescrito. Cada entrada de máquina carrega o campo `command` (default `"fanuc"`, para o ITEM 08). Teste cobrindo "app novo → 5 máquinas + biblioteca semeada" e "index existente → inalterado". Suíte verde, sem regressão.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **MAQ-01..05 só na instalação NOVA; existentes coexistem por inércia.** A migração já é guardada por `if index_path.exists()` (167): instalação antiga só **carrega** o índice e nunca é re-semeada → trocar a semente afeta apenas quem instala do zero. Quem já tem `torno-nardini` mantém. Não apagar nem injetar à força (isso seria migração separada e arriscada — Passo 5 condicional, só se o Mestre pedir). Resolve o "substitui ou convive": **novo = só MAQ-01..05; existente = mantém o seu**.
- **"Banco já preenchido" já existe — não recriar.** `data_default/library.json` tem 89 entradas e tanto `create_machine` (139-141) quanto o init (198-200) já copiam essa semente por máquina. O trabalho é fazer o **seed das 5 máquinas herdar** a semente, não escrever biblioteca nova.
- **Cada máquina nasce com `command:"fanuc"`.** Único comando real (ITEM 08); semear o campo agora evita migração depois. Demais comandos "em breve".
- **NÃO reseed a biblioteca a partir do doc Fanuc agora.** `_arquivo/2026-06-30/editor-2d/EDITOR-2D-BIBLIOTECA-FANUC.md` é semente **milling do Editor 2D** (escopo diferente da `library.json` atual). Regenerar `data_default/library.json` com o set milling é passo condicional (Passo 6), fora do escopo "5 máquinas".

## Causa raiz (validada no código)
Feature de inicialização; estado atual confirmado:
- ✔ Semente única e idempotente: o índice nasce só no `else` de `ensure_machine_store_initialized` (224-230) com `torno-nardini` fixo; `index.exists()` (167) garante idempotência → **mexer só nesse bloco** entrega as 5 sem tocar em quem já usa.
- ✔ Biblioteca por máquina já funciona: `create_machine` copia `data_default/library.json` (139-141) e o init também (198-200) → herança da semente é o mecanismo pronto a reusar no loop das 5.
- ✎ Fallbacks "torno-nardini" espalhados (15, 72, 78, 172, 176, 225, 231) viram default inválido num app que nunca cria torno-nardini → trocar o default para `"maq-01"` (ou 1ª máquina do índice) para manter coerência.
- ✎ Entrada de máquina é `{id,name}` (144, 227) — sem `command`; ITEM 08 precisa do campo → semear `command:"fanuc"` já aqui.

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **Definir o conjunto-semente** (constante): `[{id:"maq-01",name:"MAQ-01",command:"fanuc"}, … maq-05]`, ativa=`maq-01`. *Verifica:* slugs via `make_slug` batem (`MAQ-01`→`maq-01`).
Passo 2 — **Reescrever o seed do init** (224-230): em vez do índice fixo `torno-nardini`, **criar as 5 pastas** (`maq-0N/` + `presets/`) e **copiar `data_default/library.json`** para cada (reusando o trecho 198-200), depois montar `index_data` com as 5 e `active=maq-01`. Manter o ramo de **migração de legado** (`data/library.json|settings|presets` → 1ª máquina) só se quisermos herdar dados antigos; por padrão, instalação nova não tem legado. *Verifica:* teste "limpo → 5 pastas + 5 library.json + index com 5".
Passo 3 — **Trocar os fallbacks "torno-nardini"** (15/72/78/172/176/225/231) para `"maq-01"` (e `list_machines` default → as 5 ou 1ª). *Verifica:* nenhum literal "torno-nardini" como default de runtime; testes existentes ajustados.
Passo 4 — **Migração idempotente preservada:** confirmar que `index.exists()` (167) ainda curto-circuita para installs antigos (não re-semeia, não duplica). *Verifica:* teste "index pré-existente com torno-nardini → permanece igual".
Passo 5 — **(Condicional) Injetar MAQ-01..05 em installs existentes** só se o Mestre pedir: migração aditiva (não destrutiva) que adiciona máquinas faltantes ao índice sem remover as do usuário. Gate: pedido explícito.
Passo 6 — **(Condicional) Reseed da biblioteca milling** a partir de `_arquivo/2026-06-30/editor-2d/EDITOR-2D-BIBLIOTECA-FANUC.md` para `data_default/library.json`. Gate: decisão do Mestre sobre torno×milling.
Passo 7 — **Testes** em `flownc/tests/`: app novo (5 máquinas + lib), install antigo intacto, campo `command` presente.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não definia ativa padrão nem o que fazer com installs existentes → resolvido (maq-01; existentes intactos).
- Faltava notar que a biblioteca **já está semeada** (89) → evita reescrever dados.
- Faltava o campo `command` no seed (ponte com ITEM 08).

### Suposições
- Presume-se que a semente compartilhada (89 entradas) serve às 5 máquinas genéricas; se o Mestre quiser bibliotecas distintas por máquina, é trabalho extra (não assumido).
- Presume-se que nenhum consumidor depende do literal "torno-nardini" como id fixo além dos fallbacks — confirmar via busca antes do Passo 3.

### Riscos (prob × impacto)
- **Quebrar install existente (baixa × alto):** mitigado pelo guard `index.exists()`; Passo 4 testa explicitamente.
- **Fallback inválido (média × médio):** se um default continuar "torno-nardini" num app que não o cria, `set_active`/`list` apontam para máquina inexistente — Passo 3 cobre.
- **Slug colidir/diferente do esperado (baixa × baixo):** `MAQ-01`→`maq-01`; fixar os ids na constante evita surpresa.

### Pontos cegos
- **`_active_machine_id` global (15)** é lido antes do init em alguns fluxos → o default em memória deve ser `"maq-01"`, não "torno-nardini".
- **Build/PyInstaller:** `data_default/` precisa entrar no pacote (`FlowNC.spec datas`) senão a semente não acompanha o EXE — verificar (lacuna histórica conhecida).
- **`presets/`**: cada MAQ deve nascer com a pasta `presets/` (como em 135/185), senão saves quebram.

## Mudança central desta revisão
O item não cria biblioteca nova: a semente de 89 já existe e o mecanismo de herança por máquina (`create_machine`/init) já funciona. A revisão concentra tudo num único ponto seguro — o **seed de instalação nova** (224-230) — gerando 5 máquinas que herdam a semente, troca os fallbacks "torno-nardini"→"maq-01", e semeia `command:"fanuc"` para o ITEM 08; **preservando installs existentes** via o guard de idempotência já presente.

## Processo
Backend puro (dados/inicialização). Sem UI/contrato. Coordena com ITEM 08 (campo `command` do perfil) e com a regressão "biblioteca editável" (CONTEXTO §17.2) — não reintroduzir biblioteca só-leitura.

## Arquivos-chave
- `flownc/core/machine_store.py` — `ensure_machine_store_initialized` (157-232, **seed a reescrever** 224-230; guard idempotente 167; cópia da semente 198-200); `create_machine` (93-154, mecanismo de herança 139-141); fallbacks "torno-nardini" (15/72/78/172/176/225/231); `make_slug` (81-90).
- `flownc/data_default/library.json` — semente compartilhada (89 entradas) herdada por cada máquina.
- `flownc/app_paths.py` — `data_default_dir()` / `base_dir()` / `library_path()` por máquina (escopo).
- `flownc/FlowNC.spec` — conferir `datas` inclui `data_default/` (semente no EXE).
- `_arquivo/2026-06-30/editor-2d/EDITOR-2D-BIBLIOTECA-FANUC.md` — fonte só do reseed milling condicional (Passo 6).
- `flownc/tests/` — testes de inicialização (app novo / install antigo / campo command).
