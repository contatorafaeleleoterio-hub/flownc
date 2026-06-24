# HANDOFF — Painel de Edições em Lote (FlowNC / WSD v2.0)

> Documento de transferência para desenvolvimento.
> Arquivo de referência: `FlowNC_painel_final_aprovado.html` (refinado).
> Contrato visual: `design-system.html` (prevalece sobre tudo).
> Data: 2026-06-24

---

## 0. Resumo

O refinamento ocorreu em duas rodadas, sempre dentro dos tokens do design system (DS).
Nenhuma cor, raio, altura ou espaçamento fora do DS foi introduzido. A regra ISA-101
("tela quieta, cor reservada para anomalia/ação") guiou todas as decisões.

Princípio reforçado: **um único elemento laranja sólido grande por tela = o botão Executar**.
Todas as demais ações usam laranja com menos peso (ou recuam para secundário/fantasma).

---

## 1. Lista de mudanças (refinado × mockup original)

### Rodada 1 — conformidade com o DS
1. **Sombras laranja removidas** de `.sbnav__item.active`, `.btn-add`, `.btn-sm.primary`,
   `.btn-cta`, `.btn-save`, `.btn-confirm`. Em `.fab-add` (depois descontinuado) e
   `.btn-exec` foram trocadas por `--shadow` / `--shadow-2` neutros do DS.
   *Motivo:* o DS só define sombras neutras; glow laranja é "brilho de marketing" proibido.
2. **Alturas normalizadas à escala oficial** (CTA 56 · padrão 44 · fantasma 34 · campo 40):
   `.fin` / `.cc-field` / `.fin-hint` 38 → **40**; `.btn-add` / `.btn-save` 38 → **44**;
   `.btn-confirm` 40 → **44**.
3. **Espaçamentos off-scale remapeados** ao vizinho válido da escala (4·8·12·16·24·32·40·48·64):
   `--sp-2` 2→4 · `--sp-6` 6→8 · `--sp-10` 10→12 · `--sp-14` 14→16 · `--sp-20` 20→24.
   Remapeados na raiz, sem reescrever cada uso.
4. **Executar promovido a CTA** (`.btn-exec`): 40 → **56px**, fonte 14→15, ícone 16→18.
   Rodapé `--h-bottom` 58 → **72px** para acomodar.
5. **Estado de progresso de gravação** criado (antes inexistente): novo `#modal-progress`
   usando o token `.prog` do DS. `executeAll()` reescrito para animar
   "Gravando N de N programas" antes de abrir o relatório.
6. **Lógica de colapso de chips corrigida:** qualquer chip de conflito é sempre promovido a
   visível (independente da posição) e recebe o glifo ⚠ no `.ci`.

### Rodada 2 — ISA-101 / legibilidade industrial
7. **FAB flutuante removido.** "Adicionar Programas" virou **botão secundário** (`.btn-addprog`,
   34px, fantasma) dentro de uma nova **toolbar do cartão** (`.work-toolbar`), com contador
   "N programas na área de trabalho".
   *Motivo:* dois laranjas grandes (FAB + Executar) empilhados no mesmo canto criavam
   conflito de ação e risco de clique trocado durante a rolagem.
8. **Executar com peso de forma de ação terminal:** contorno interno
   `inset 0 0 0 2px rgba(33,19,10,.22)` (tom `--on-accent`), além do tamanho.
   *Motivo:* ISA-101 — o crítico deve ser legível por forma, não só por área.
9. **Estado "aguardando importação"** no Editor de Lote (`.lote-editor.await-import`):
   com a fila vazia, o corpo do editor é atenuado e surge a dica âmbar
   "Importe programas para começar".
10. **Escala tipográfica enxugada:** eyebrows 9/10px → **11px**; textos funcionais
    (hints, chips, metadados, sub-labels, badges) 11px → **12px**.
11. **Contraste de estado elevado:** "(sem edições)" `tx-3→tx-2`; hint de campo `tx-3→tx-2`;
    `.flbl` `tx-3→tx-2`; separadores do rodapé `border-strong→tx-3`.

---

## 2. Componentes alterados — comportamento, estados e tokens

### 2.1 `.btn-exec` — Executar (CTA terminal)
- **Comportamento:** abre o diálogo de confirmação (`openConfirm()`). Não grava direto.
- **Estados:**
  - *normal:* `background: --accent` · `color: --on-accent` · `box-shadow: inset 0 0 0 2px rgba(33,19,10,.22), --shadow`
  - *hover (`:not(:disabled)`):* `background: --accent-hv`
  - *active:* sem transform (mantém estabilidade do alvo)
  - *disabled:* `background: --sec-tint` · `color: --tx-3` · `box-shadow: none` · `cursor: not-allowed`
  - *erro:* n/a (o erro bloqueante vive no `.blocker-banner`; Executar fica habilitado mas a confirmação lista avisos)
- **Tokens:** altura **56px** · padding `0 32px` · `radius-md (8px)` · fonte `700 15px` · ícone 18px.

### 2.2 `.btn-add` — Adicionar edição aos arquivos (ação reversível)
- **Comportamento:** anexa a edição montada como chip nas linhas marcadas (`addEdit()`).
  **Habilitado somente com ≥1 programa marcado** (regra inegociável).
- **Estados:**
  - *normal:* `background: --accent` · `color: --on-accent` · sem sombra
  - *hover (`:not(:disabled)`):* `--accent-hv`
  - *disabled:* `background: --sec-tint` · `color: --tx-3` · `cursor: not-allowed` + **tooltip de dica**
    ("Selecione ao menos um programa") via `.tooltip-wrap .tip`
- **Tokens:** altura **44px** · padding `0 18px` · `radius-md` · fonte `700 13px`.

### 2.3 `.btn-addprog` — Adicionar programas (toolbar do cartão; ex-FAB)
- **Comportamento:** abre o painel direito em modo Importar (`openImporter()`).
- **Estados:**
  - *normal:* `background: --surface` · `color: --tx-1` · `border: 1px --border-strong`
  - *hover:* `background: --sec-tint` · `border-color: --tx-3`
  - *focus-visible:* `box-shadow: --ring`
  - *disabled / erro:* n/a
- **Tokens:** altura **34px** (fantasma) · padding `0 14px` · `radius-md` · fonte `600 13px` · ícone 15px.
- **Container `.work-toolbar`:** `padding: 12px 16px` · `border-bottom: 1px --border` · `background: --surface`.
  Label `.work-toolbar__label` em `--tx-2`, número em `.mono` `--tx-1`.

### 2.4 `.btn-verif` — Abrir no Verificador (secundário)
- **Comportamento:** navega para a tela dedicada de Verificação (`goScreen('verify')`). **Nunca grava.**
- **Estados:** *normal* `--surface` / borda `--border-strong`; *hover* `--sec-tint`; *focus* `--ring`.
- **Tokens:** altura **44px** · padding `0 16px` · `radius-md` · fonte `600 13px`.
- **Separação visual:** divisor `|` (`--tx-3`) entre Verificador e Executar no rodapé.

### 2.5 Chips de ação (`.chip`) e colapso
- **Comportamento:** clique abre/fecha a gaveta inline de detalhe (`expandChip()`).
  Até 2 visíveis; demais colapsam em `+N`. **Todo chip de conflito é sempre promovido a visível.**
- **Estados / variantes (cor por operação, do DS):**
  - `.chip.sub` → `--accent-bg` / `--accent-bd` / texto `--accent-ac`
  - `.chip.ins` → `--ok-bg` / `--ok-bd` / `--ok`
  - `.chip.ren` → `--info-bg` / `--info-bd` / `--info`
  - `.chip.rem` → `--err-bg` / `--err-bd` / `--err`
  - `.chip.warn` (conflito) → `--warn-bg` / `--warn-bd` / `--warn` + glifo ⚠ no `.ci`
  - `.chip.applied` (pós-execução) → estado "✓ Aplicado"
  - *hover:* `filter: brightness(.97)`
- **Tokens:** fonte `600 12px` · `.ci` `700 12px mono` · padding `3px 8px` · `radius-sm (4px)`.
- **`.chip-more` (+N):** `--sec-tint` / borda `--border` / `--tx-2`, fonte `600 12px`.
- **`.chip-none` (—):** `--tx-2`, fonte `400 12px`.

### 2.6 Editor de Lote (`.lote-editor`)
- **Comportamento:** monta a edição ativa em 4 abas segmented (Substituir · Inserir · Renomear · Remover).
- **Estados:**
  - *normal:* corpo plenamente interativo.
  - *await-import (fila vazia):* `.lote-editor__body` com `opacity:.5` + `pointer-events:none`;
    dica `.editor-hint` visível (`--warn` / `--warn-bg` / `--warn-bd`, pill).
- **Tokens:** `border-bottom: 1px --border-strong` · padding-block `16px` (12px abaixo de 1500px).

### 2.7 Modal de progresso (`#modal-progress`)
- **Comportamento:** aparece entre Confirmar e Relatório; barra animada por programa,
  contador "N de N". Bloqueia interação. Ao concluir, abre o relatório.
- **Estados:** *gravando* (barra 0→100%); *concluído* → fecha e abre relatório.
- **Tokens:** `.prog` track `--sec-tint` (h 10px, pill) · `.prog span` fill `--accent` ·
  contador `600 13px`, número em `.mono --tx-1`.

### 2.8 Campos (`.fin`, `.cc-field`)
- **Estados:** *normal* borda `--border` / fundo `--bg`; *focus* borda `--brand-blue` + `--ring`;
  *(DS adiciona `.err` `--err`, `.ok` `--ok`, `.dis` `--sec-tint`)*.
- **Tokens:** altura **40px** (campo) · `radius-sm` · texto `600 13px mono`.

### 2.9 Tipografia (escala consolidada)
| Tier | px | Uso |
|------|----|-----|
| Eyebrow / uppercase | 11 | `.flbl`, `.exphead`, `.exp-title`, `.cc-grp`, `.vt-hd`, `.sbnav__grp` |
| Secundário | 12 | hints, `.chip`, `.chip-more`, `.ms-lbl`, metadados, sub-labels, badges |
| Corpo / UI | 13 | linhas de programa, botões, corpo |
| Ênfase / título | 14–16 | títulos de seção, CTA, nome de tela |
| Números mono | 16 | contadores do rodapé |

---

## 3. Decisões de interação que o desenvolvedor DEVE respeitar

1. **"Adicionar edição" desabilitado sem seleção** — inegociável. Com nada marcado:
   botão disabled + tooltip de dica. Habilita só com ≥1 checkbox.
2. **Executar é a única ação que grava.** Nada antes dele toca o arquivo — incluindo
   adicionar chips. Conferir ≠ Publicar.
3. **Confirmação proporcional ao risco:** Executar pede **uma** confirmação explícita
   (com preview: N programas · N alterações · N avisos). Ações reversíveis
   (marcar, adicionar chip, expandir detalhe, importar) **não** pedem confirmação.
4. **Conflitos âmbar não bloqueiam Executar** — aparecem no diálogo e no relatório.
   O **único** bloqueio real é colisão de nomes no Renomear (`.blocker-banner`).
5. **Renomear é tudo-ou-nada:** valida o lote inteiro antes de mover qualquer arquivo.
6. **Estado de progresso é obrigatório** entre Confirmar e Relatório — gravação atômica +
   SHA-256 leva tempo real em lotes grandes; o operador precisa ver que não travou.
7. **Chip de conflito nunca pode ser escondido** pelo colapso `+N`.
8. **Verificador e Executar têm risco oposto** — manter separação visual (divisor) e
   pesos distintos. Verificador nunca grava.
9. **Semântica de cor fixa:** laranja = ação; âmbar = conflito/atenção; vermelho = erro
   bloqueante. Nunca misturar papéis. Nunca branco sobre laranja (usar `--on-accent #21130A`).
10. **Painel direito** desliza da direita (~150–200ms ease-out), overlay com leve
    escurecimento, fecha sem perder edições montadas. Salvar no painel grava imediato
    (sem criar chip pendente).

---

## 4. O que NÃO foi alterado (decisões mantidas)

- **Logomarca** — referência ao asset oficial (`flownc/assets/brand/logo_flownc.png`) com
  fallback de texto via `onerror`. **Não recriada/aproximada** (§7). Dev aponta o caminho real.
- **Motor de borda CNC** — `M8` não casa em `M80` nem `T1.0`. Regra do motor, intocada pela UI.
- **Remover = trocar por vazio**, sempre explícito; linhas que ficam vazias são apagadas.
- **Sem backup no app** — fonte de verdade é o PC dos programadores; gravação atômica + SHA-256 duplo.
- **Edições rodam em cadeia, na ordem do lote** — sem reordenação silenciosa.
- **Verificação = tela dedicada** (item de menu próprio), não embutida no Executar.
- **Funções futuras** permanecem como itens de menu desabilitados ("disponível em breve").
- **Estrutura de 3 zonas + menu + rodapé** e o **foco no programa** (chip na linha do programa)
  — princípios aprovados, mantidos.
- **`--accent-ac` (#A8430A)** no texto do chip `.sub` — mantido como variante de contraste de
  texto sobre tint (não trocado pelo `--accent` cru). *Pendência de espelho:* registrar essa
  variante no DS.
- **Cores, raios e fontes** — nenhum token novo. Tudo derivado de `design-system.html`.

---

## 5. Pendências de sincronização (regra do espelho mockup ↔ DS)

Itens a refletir em `design-system.html` e `PAINEL-LOTE-WSD-v2.md` antes do fechamento:
- Registrar o **botão secundário "Adicionar programas"** + `.work-toolbar` (substitui o FAB).
- Descontinuar formalmente o **pill-FAB** no DS.
- Registrar o **peso de forma do Executar** (contorno interno de ação terminal).
- Registrar o estado **await-import** do Editor de Lote.
- Registrar a **escala tipográfica consolidada** (11/12/13/14–16/16mono).
- Registrar a variante de texto **`--accent-ac`** do chip `.sub`.
