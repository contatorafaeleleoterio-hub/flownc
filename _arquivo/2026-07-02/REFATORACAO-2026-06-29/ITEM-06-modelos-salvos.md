# ITEM 06 — Acesso rápido a modelos salvos + botão salvar acende

**Status:** pendente (plano revisado e completo) · **Tipo:** UI/UX (+ backend condicional) · **Prioridade:** 6 · **Depende de:** persistência por máquina (compartilha com o ITEM de seletor de máquina)
**Revisado em 2026-06-30** após auditoria de código (contrato `01`: `model-wrap` 1128-1136, `model-select`/`saveModel` 1908-1950, seed `savedModels` 1627, combos `.cc`/`.cc-caret` 1146-1195/1870-1880; backend `web_bridge.py`: persistência só da **biblioteca de códigos** via `library_store` 50-79/319-369 — **nenhuma** de modelos).

## Objetivo
Nos controles do compositor de edição:
1. **Acesso rápido a modelos (setups):** botão ícone **marcador** → **popover** listando os setups salvos; clicar aplica (preenche aba + campos).
2. **Botão salvar acende:** o botão "Salvar modelo" muda para a **cor de ação (laranja)** quando o campo obrigatório da aba ativa tem conteúdo ("dá pra salvar isto").
3. Botões de salvar existentes preservados.

## Meta (critério de conclusão)
Popover lista os setups e, ao clicar, aplica a edição (mesmo efeito de `applyModel`); o botão "Salvar modelo" fica laranja **somente** quando a validação da aba ativa passa (sub→from&to, ins→block, ren→prefix, rem→code), igual à guarda de `saveModel()` (1927-1930); cinza/`.ghost` caso contrário. Fidelidade conferida item a item contra contrato `01` + DS `03`; suíte verde, sem regressão.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Local: no `model-wrap` (1128), NÃO ao lado de cada `cc-caret`.** Um "modelo/setup" é a **edição inteira** (`{tab,data}`, ver `saveModel` 1931), não o valor de um campo isolado — por isso pertence ao bloco que já hospeda salvar/aplicar modelos, não às setas das gavetas de código (que listam códigos, não setups). Corrige a premissa do plano antigo ("ao lado da seta"). O marcador fica ao lado do "Salvar modelo".
- **Trocar o `<select id="model-select">` (1129) pelo botão marcador + popover.** Melhor prática (o select "Modelos salvos…" é o mesmo dado, com pior UX); não manter os dois. `applyModel()` (1913) é reusado pelo clique no item do popover.
- **"Acende" = o "Salvar modelo" existente (1132) muda de `.ghost` → cor de ação.** Não criar 2º botão. Reusa a validação por aba que `saveModel` já tem, num `refreshSaveDirty()` ligado aos `input` dos campos do compositor.
- **Persistência real é backend e fica condicional.** Hoje `savedModels` é só array JS em memória (seed 1627) — **some ao fechar o app**; o backend só persiste a *biblioteca de códigos* (`library_store`), não modelos. O popover/acende é UI e entra já; a persistência por máquina vira passo backend espelhando `library_store` (ver Passo 4), alinhado ao ITEM de seletor de máquina (perfil por máquina).

## Causa raiz (validada no código)
- ✔ Modelo = edição inteira: `saveModel` monta `_pendingModel={tab,data,label}` (1931) e `applyModel` reaplica aba+campos (1917-1922) → o acesso rápido pertence ao compositor, não ao campo. Sustenta a decisão de local.
- ✔ "Acende" tem fonte de verdade pronta: a guarda de `saveModel` (1927-1930) já define "tem conteúdo salvável" por aba → reusar a mesma condição em `refreshSaveDirty()`; não inventar regra nova.
- ✔ Persistência inexistente: `savedModels` é literal JS (1627) sem ponte; `web_bridge.py` só carrega/salva `library` (50-79, 319-369) → confirmar com o Mestre que modelos voláteis-por-sessão não bastam; persistir exige store novo (Passo 4).

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **"Salvar acende" (só front, sem backend):** `refreshSaveDirty()` aplica/remove uma classe de ação no botão "Salvar modelo" conforme a validação da aba ativa (espelha 1927-1930). Ligar aos eventos `input` dos campos do compositor (`sub-from/sub-to/ins-block/ins-pos/ren-prefix/rem-code`) e ao `switchTab`. *Verifica:* digitar nos campos acende; limpar apaga; troca de aba reavalia.
Passo 2 — **DS:** definir o **botão marcador**, o **popover de modelos** (lista, item, vazio) e o **estado "ação" do salvar** (token laranja já existente, não criar cor). *Verifica:* componentes no DS sem variante de cor nova.
Passo 3 — **Contrato `01`:** no `model-wrap` (1128), substituir o `<select id="model-select">` por `<button>` marcador → popover montado de `savedModels` (item `onmousedown` chama `applyModel`-equivalente por índice). Remover `refreshModels`/`applyModel` do select e religar à nova UI. *Verifica:* popover lista e aplica; setup aplicado preenche aba+campos.
Passo 4 — **(Condicional, backend) Persistência por máquina:** criar `core/models_store.py` espelhando `library_store` (load/save em `app_paths` por máquina) + slots na bridge (`load_models`/`save_model`), e o JS passa a ler/gravar via ponte (fallback array JS sem bridge). Gate: confirmação do Mestre + alinhamento com o ITEM de seletor de máquina. *Verifica:* salvar modelo, fechar e reabrir o app → modelo persiste na máquina ativa.
Passo 5 — **Fidelidade + teste:** conferir popover/acende contra DS nos breakpoints (`model-select` colapsa em 713); teste do `refreshSaveDirty` por aba e, se Passo 4, teste de `models_store`.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo localizava o botão no campo errado → corrigido (compositor).
- Plano antigo não notava que modelos **não persistem** hoje → Passo 4 condicional.
- Faltava reaproveitar a validação por aba para o "acende" → Passo 1 reusa 1927-1930.

### Suposições
- Presume-se token laranja de ação já no DS (usado no `#btn-exec`/`.cta`) → reusar, não criar.
- Presume-se que volátil-por-sessão é insuficiente para o usuário → por isso Passo 4; confirmar prioridade com o Mestre (UI pode entrar antes da persistência).

### Riscos (prob × impacto)
- **Modelos somem ao fechar (alta × médio):** sem o Passo 4 a feature parece quebrada ("salvei e sumiu"); mitigar entregando 1+4 juntos ou avisando no toast que é da sessão.
- **Popover x foco/scroll (média × baixo):** popover precisa fechar em clique-fora como os combos (`closeCombos` 1880-1882) — reusar o mesmo padrão.
- **Divergência de cor do "acende" (média × médio):** usar o token de ação exato; laranja aproximado = defeito.

### Pontos cegos
- **`switchTab` reavalia o acende:** trocar de aba muda o campo obrigatório → `refreshSaveDirty()` deve rodar no `switchTab`, não só no `input`.
- **Persistência por máquina:** o store deve ser escopado à máquina ativa (como `library_path()`), senão modelos vazam entre máquinas — acoplar ao ITEM de seletor de máquina.
- **Estado vazio do popover:** sem modelos salvos, mostrar mensagem (não popover vazio), espelhando `cc-empty` (1896).

## Mudança central desta revisão
Reposiciona a feature: o acesso rápido vive no **compositor** (substituindo o select de modelos por marcador+popover), não ao lado das setas de código; o "acende" reusa o botão "Salvar modelo" e a validação por aba já existentes. E expõe o ponto cego real — **modelos não são persistidos** (só a biblioteca de códigos é) — separando a UI (entra já) da persistência por máquina (passo backend condicional, alinhado ao seletor de máquina).

## Processo
UI → **DS (`03`/`04`: marcador + popover + estado ação) → contrato `01` (`model-wrap`/`refreshSaveDirty`/popover) → app**; persistência (Passo 4) = backend `core/models_store.py` + bridge, espelhando `library_store`.

## Arquivos-chave
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `model-wrap` (1128-1136, trocar select por marcador+popover; botão salvar 1132 = "acende"); `model-select`/`applyModel`/`saveModel`/`confirmSaveModel` (1908-1950); guarda de validação por aba (1927-1930); seed `savedModels` (1627); padrão de clique-fora dos combos (`closeCombos` 1880-1882); colapso responsivo `model-select` (713).
- `flownc/ui/web_bridge.py` — `library_store` como **molde** (load/save 50-79, 319-369; `app_paths.library_path()`); criar análogo de modelos no Passo 4.
- `flownc/core/library_store.py` — referência de `load/save` + `app_paths` para o futuro `models_store.py`.
- DS `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04`) — marcador, popover, token de ação (laranja) existente.
