# ITEM 05 — Indicador "Editado" (marca discreta)

**Status:** pendente (plano revisado e completo) · **Tipo:** UI · **Prioridade:** 5 · **Depende de:** noção de "programa editado" (deriva de `f.chips`, compartilha com 03/04)
**Revisado em 2026-06-30** após auditoria de código (contrato `01`: `exphead` 1258-1264, grid `.exphead/.exprow` 385/394 + colapsos responsivos 694-700/756-780, `renderFiles` 2075-2140, linha `nm-line`/`chips-cell` 2104, `chip-none` 2088).

## Objetivo
Sinalizar de forma **discreta** quais programas têm alteração planejada, sem poluir a lista. Programa com edição mostra uma marca ✓ (verde semântico do DS); programa sem edição não mostra nada extra.

## Meta (critério de conclusão)
Programa com `f.chips.length>0` exibe a marca "Editado"; com `chips` vazio, não exibe. A marca **some sozinha** após o reset dos ITENS 03/04 (porque deriva de `chips`, que o reset zera). Fidelidade conferida item a item contra contrato `01` + DS `03`; nenhum grid-template quebrado nos 4 breakpoints; suíte verde, sem regressão.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Semântica: "Editado" = tem edição planejada** (pré-publicação), derivado de `f.chips.length>0`. **Não** é "foi gravado": após publicar, os ITENS 03/04 zeram as edições e os chips, então não existe estado persistido de "gravado" no modelo — criá-lo seria item próprio de backend, fora do escopo (ITEM 05 é UI). A própria meta do plano antigo ("some no reset") só fecha com este significado. Não precisa perguntar ao Mestre.
- **NÃO criar coluna física nova no grid.** A `chips-cell` já vive na coluna principal e já distingue editado (chips) de não-editado (`chip-none` "—", linha 2088). Uma 6ª coluna de grid obrigaria mexer em `.exphead`/`.exprow` (385/394) **e** nos 3 colapsos responsivos (694/699/700) + regras de edição (756-780) — custo alto e redundante. Decisão por boa prática: a marca "Editado" é um **badge discreto inline** no `nm-line` (ao lado do nome), reusando token verde do DS. (Se o Mestre exigir coluna física, vira o Passo 4 condicional.)

## Causa raiz (validada no código)
Feature nova; pré-condições confirmadas:
- ✔ O "programa editado" já é derivável sem novo backend: `renderFiles` (2080) tem `f.chips`; `chips.length===0` já é o ramo "sem edição" (2088). A marca lê o mesmo dado.
- ✔ Reset já cobre a limpeza: chips vêm de `_rebuild_derived()` (ITEM 03); zerar edições esvazia `chips` → a marca derivada some automaticamente, sem código de limpeza dedicado. (Corrige o ✎ do ITEM 03: "campo da coluna Editado" não é um campo novo a limpar — é derivado.)
- ✔ Coluna física custa caro: o grid `28px | 1fr | 116px | 76px | 176px` se repete e colapsa em 4 lugares (385/394/694/699/700) → 5ª coluna multiplicaria a edição e o risco de quebra responsiva.

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **DS: definir o badge "Editado"** em `03`/`04`: marca ✓ pequena, token verde semântico existente (não criar cor nova), com rótulo/tooltip "Editado" e estado vazio = ausência. *Verifica:* componente registrado no DS, sem variante de cor nova.
Passo 2 — **Contrato `01` (apenas a coluna principal):** em `renderFiles` (~2104), no `nm-line`, quando `f.chips.length>0`, inserir `<span class="edited-mark" title="Tem edição planejada">✓</span>` antes/depois do nome (definir no DS). CSS `.edited-mark` discreto. **Sem** tocar em grid-template. *Verifica:* montar edição → marca aparece; remover todas → some.
Passo 3 — **Reset (03/04):** nenhum código novo — confirmar por teste que após `clearEdits`/reset a marca desaparece (deriva de chips vazio). *Verifica:* teste/checagem visual "reset → sem marca".
Passo 4 — **(Condicional) Coluna física de grid** só se o Mestre exigir cabeçalho "Editado" dedicado: aí incluir a coluna em `.exphead`/`.exprow` (385/394) **e** ajustar os 4 colapsos responsivos (694/699/700/756-780) + o `<div></div>` extra do header (1263). Gate: pedido explícito do Mestre.
Passo 5 — **Teste/fidelidade:** conferir os 4 breakpoints (não quebrou layout) e o estado vazio; espelhar fixtures dos testes de render se houver.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não resolvia a semântica (planejado vs gravado) → resolvido (planejado, derivado de chips).
- Plano antigo assumia "campo a limpar no reset" → não há campo; é derivado (corrige o ✎ do ITEM 03).
- Faltava notar o custo de grid da "coluna" literal → vira passo condicional.

### Suposições
- Presume-se que existe token verde semântico no DS reutilizável (provável `--ok`/sucesso). Confirmar no Passo 1; se não houver, definir 1 token, não uma paleta.
- Presume-se que `nm-line` (2104) comporta a marca sem empurrar os chips para fora em telas estreitas — validar no breakpoint 699/700 (onde colunas somem).

### Riscos (prob × impacto)
- **Redundância visual (média × baixo):** marca + chips dizem "editado" duas vezes; mitigado por ser discreta (✓ pequeno), não um segundo bloco.
- **Quebra responsiva se virar coluna (média × alto):** só no Passo 4; por isso é condicional e gated.
- **Fidelidade ao DS (média × médio):** usar token verde existente, não inventar cor — divergência = defeito.

### Pontos cegos
- **Telas estreitas:** no colapso 699/700 a `chips-cell` e o nome dividem 1fr; garantir que a marca não force overflow.
- **Acessibilidade:** a marca não pode ser só cor — manter ✓ + `title`/`aria-label` "Editado".
- **Conflito:** programa com chip de conflito ainda é "editado" → a marca aparece; não confundir com aviso âmbar (são sinais distintos).

## Mudança central desta revisão
O item deixa de ser "nova coluna no grid" e passa a **marca discreta derivada de `f.chips`**, no `nm-line`. Isso fecha a semântica (editado = tem edição planejada), elimina código de limpeza no reset (é derivado), e evita a churn dos 4 grids responsivos — guardando a coluna física como passo condicional só se o Mestre pedir.

## Processo
UI → **DS (`03`/`04`: badge + token verde) → contrato `01` (`renderFiles`/`nm-line` + CSS `.edited-mark`) → app (sem backend novo; só fidelidade + teste)**, conferindo item a item.

## Arquivos-chave
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `renderFiles` (2075-2140, marca no `nm-line` 2104; ramo `chips.length===0` 2088); `exphead` (1258-1264, `<div></div>` extra 1263 só se virar coluna); grids `.exphead/.exprow` (385/394) e colapsos responsivos (694/699/700/756-780) — **só tocar no Passo 4 condicional**.
- `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04`) — badge "Editado" + token verde semântico (confirmar/definir 1 token).
- `flownc/ui/web_bridge.py` — sem mudança; `chips` derivam de `_rebuild_derived` (ITEM 03), reset já cobre.
