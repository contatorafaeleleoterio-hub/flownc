# ITEM 08 — Seletor de comando (controle/linguagem da máquina)

**Status:** pendente (plano revisado e completo) · **Tipo:** backend + UI · **Prioridade:** 8 · **Depende de:** ITEM 07 (campo `command` no perfil)
**Revisado em 2026-06-30** após auditoria de código (contrato `01`: `dialect` 1285 + `toggleDialect` 2982-3008, `machine-select` 995-1004, `CODE_LIB` hardcoded 1597-1607; `web_bridge.py`: `selectMachine` reloada library 249-274, `machines`/`activeMachineId` no estado 77-78; `machine_store.py`: entrada `{id,name}` sem `command`).

## Objetivo
Tornar **real** o seletor de comando (Fanuc/Siemens/Haas/Mazak): o comando é atributo da **máquina ativa** (1 máquina = 1 comando); selecionar persiste no perfil e passa a reger quais códigos/regras a edição oferece. **Fase 1: seletor real + Fanuc ligado ao perfil; demais "Em breve" com a estrutura pronta.**

## Meta (critério de conclusão)
O pill `dialect` (1285) deixa de ser fixo "Fanuc": lê `command` da máquina ativa e, ao escolher um comando **disponível**, grava no perfil (via bridge) e recarrega a biblioteca/regras; comandos não-disponíveis seguem "Em breve" (sem gravar). Persistência sobrevive a reabrir o app (lê de `index.json`). Só Fanuc disponível na Fase 1. Suíte verde, sem regressão; teste cobrindo "trocar comando → persistido + estado recarregado".

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Comando vive no perfil de máquina, não solto.** Confirmado pelo entendimento do Mestre (cada máquina roda um comando) e pelo código: o estado já expõe `machines`/`activeMachineId` (77-78) e `selectMachine` já recarrega a biblioteca da máquina (255-274). O `command` é só mais um campo do perfil (semeado pelo ITEM 07).
- **O pill `dialect` (1285) é O seletor.** Reusar o `toggleDialect` existente (2982); trocar o `guide2D("em breve")` (2999) por escrita real **apenas** para comandos disponíveis. Não criar 2º seletor. (Futuro possível: mover o pill para perto do `machine-select` no header — não obrigatório agora.)
- **Faseamento explícito.** Fase 1 = selecionar/persistir o comando + Fanuc real. Fase 2 (condicional) = **motor de regras por dialeto** e unificar `CODE_LIB` com a biblioteca por máquina (hoje `CODE_LIB` é constante JS 1597, igual para toda máquina — é a dívida real para "o comando define quais códigos existem"). Escopo grande → atrás de gate.
- **"Trocar comando recarrega biblioteca" = reusar o reload de `selectMachine`.** Como biblioteca já é por máquina, na Fase 1 o reload do comando reaproveita o mesmo caminho; a diferenciação real por dialeto é Fase 2.

## Causa raiz (validada no código)
- ✔ Seletor é só visual: `toggleDialect` (2982-3008) monta um menu onde só "Fanuc" tem `.on` e os demais chamam `guide2D(...em breve)` (2999) — nada grava nem recarrega.
- ✔ Infra de troca já existe: `selectMachine` (249-274) persiste ativo e **reload da library** da máquina → molde pronto para um `setMachineCommand` análogo.
- ✎ Perfil não tem `command`: entrada `{id,name}` em `machine_store` → **ITEM 07** adiciona `command:"fanuc"`; ITEM 08 lê/escreve. Dependência dura.
- ✎ `CODE_LIB` é constante JS (1597-1607), **não** vem da máquina/comando → na Fase 1 o comando não muda os códigos de fato; "código muda de função por comando" exige a Fase 2 (CODE_LIB ← biblioteca por máquina/comando). Registrar para não prometer demais.

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **Backend: campo + slot.** Garantir `command` no perfil (vem do ITEM 07) e adicionar `setMachineCommand(machine_id, command)` em `machine_store`/bridge, espelhando `set_active_machine_id` (gravação atômica no `index.json`, valida comando ∈ disponíveis). Expor `command` da ativa no estado (junto de 77-78). *Verifica:* teste "set command → index.json atualizado + estado reflete".
Passo 2 — **DS: seletor de comando** com estados **disponível/ativo** e **em breve** (já há `.ctx-item.on`/`.dis`/`.soon` no contrato — formalizar no DS). *Verifica:* componente no DS sem variante nova.
Passo 3 — **Contrato `01`:** `dialect` (1285) passa a refletir `command` da ativa; `toggleDialect` (2982): item disponível → chama `setMachineCommand` via bridge + `_applyState` + reload; item "Em breve" → mantém `guide2D` (2999), sem gravar. *Verifica:* abrir app, trocar p/ Fanuc (no-op visual estável), reabrir → comando persiste; clicar "Haas" → aviso, sem mudar nada.
Passo 4 — **(Condicional, Fase 2) Motor de regras por dialeto + `CODE_LIB` por máquina/comando.** Modelar regras (quais códigos existem, inserção, significado) por comando e alimentar os combos a partir da biblioteca da máquina (substituindo a constante 1597). Gate: recorte aprovado pelo Mestre (escopo grande). *Verifica:* trocar comando muda o conjunto de códigos ofertado.
Passo 5 — **Teste/fidelidade:** persistência do comando, no-op seguro dos "em breve", e que a Fase 1 não altera o conjunto de códigos (CODE_LIB intacto) — evitando falsa expectativa.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não separava "selecionar comando" (Fase 1) de "regras por dialeto" (Fase 2) → faseado.
- Faltava notar que `CODE_LIB` é constante JS, não por máquina → é a dívida central da Fase 2.
- Faltava o slot de persistência do comando (Passo 1).

### Suposições
- Presume-se que o ITEM 07 entregou `command:"fanuc"` no perfil; sem ele, o Passo 1 cria o campo. Coordenar ordem 07→08.
- Presume-se que, na Fase 1, manter `CODE_LIB` fixo é aceitável (Fanuc é o único real) — confirmar que isso não confunde o usuário (ver Risco).

### Riscos (prob × impacto)
- **Falsa expectativa (alta × médio):** selecionar "Fanuc" sem mudar nada visível pode parecer quebrado; mitigar deixando só Fanuc disponível (sem alternativa real a clicar) e textos claros.
- **Escopo da Fase 2 (alta × alto):** motor de regras por dialeto é grande; isolado atrás de gate, não bloqueia a Fase 1.
- **Inconsistência perfil↔UI (média × médio):** se o pill não reler `command` ao trocar de máquina, mostra comando de outra máquina — Passo 3 deve reagir a `activeMachineId`.

### Pontos cegos
- **Troca de máquina (ITEM seletor de máquina):** ao trocar de máquina, o pill `dialect` deve atualizar para o `command` da nova ativa (acoplar ao fluxo `selectMachine`).
- **Validação do comando:** `setMachineCommand` deve rejeitar comando inexistente/“em breve” (não persistir Haas como ativo).
- **Build:** nenhum asset novo; mas se a Fase 2 trouxer arquivos de regras por dialeto, incluir em `FlowNC.spec datas`.

## Mudança central desta revisão
Separa o item em duas fases reais: **Fase 1** entrega o seletor *de verdade* como atributo persistido do perfil de máquina (slot `setMachineCommand` espelhando `selectMachine`), com Fanuc ligado e os demais "Em breve"; **Fase 2** (gated) ataca a dívida que o plano antigo escondia — `CODE_LIB` é uma constante JS única, e só um motor de regras por dialeto faz "o comando mudar quais códigos existem e seu significado". Assim a Fase 1 entrega valor sem prometer o que o código ainda não sustenta.

## Processo
UI+Backend → **DS (seletor de comando, estados) → contrato `01` (`dialect`/`toggleDialect`) → bridge/`machine_store` (`setMachineCommand`)**; Fase 2 = modelo de dados de regras por comando + `CODE_LIB` por máquina.

## Arquivos-chave
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `dialect` (1285) e `toggleDialect` (2982-3008, ponto de tornar real / manter "em breve"); `machine-select` (995-1004, troca de máquina deve atualizar o pill); `CODE_LIB` (1597-1607, **constante a unificar na Fase 2**); `_applyState` (1625).
- `flownc/ui/web_bridge.py` — `selectMachine`/reload library (249-274, molde); `listMachines`/estado `machines`/`activeMachineId` (77-78, 244-293); adicionar `setMachineCommand` + `command` no estado.
- `flownc/core/machine_store.py` — entrada de perfil (add `command`, vem do ITEM 07); `set_active_machine_id` (37-65, molde de gravação atômica) → análogo `set_machine_command`.
- `flownc/core/library_store.py` / `app_paths.py` — biblioteca por máquina (base da Fase 2: biblioteca por comando).
- `_arquivo/2026-06-30/editor-2d/EDITOR-2D-BIBLIOTECA-FANUC.md` — fonte das regras/códigos Fanuc para a Fase 2.
