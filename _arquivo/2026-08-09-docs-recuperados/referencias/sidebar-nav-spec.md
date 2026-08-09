# GAVETA DE NAVEGAÇÃO LATERAL — ESPECIFICAÇÃO TÉCNICA COMPLETA
## FlowNC Design System · Componente: `<SidebarNav>`

**Versão:** 1.0  
**Data:** 2026-06  
**Aplicação:** Painel principal do sistema FlowNC  
**Tema de referência:** App Escuro (`design-system.html`, token group `[data-theme="escuro"]`)  
**Metodologia:** Atomic Design — Brad Frost · 5 camadas hierárquicas  
**Uso deste documento:** Prompt de especificação para IA geradora de código ou briefing direto para time de desenvolvimento front-end

---

## 0. RESUMO EXECUTIVO

A Gaveta de Navegação Lateral é o componente de orientação primária do sistema FlowNC. Ela organiza o acesso às funcionalidades em grupos temáticos, comunica o item de rota atual, sinaliza disponibilidade de itens e permite ao usuário controlar o espaço útil da tela recolhendo ou expandindo a gaveta mediante um handle (tab) posicionado na borda direita do componente, verticalmente centrado na viewport.

**Dois estados exclusivos:**
| Estado | Largura | Conteúdo renderizado |
|---|---|---|
| **Expandida (aberta)** | `220px` | Ícone + rótulo + seções com label + dot de status + seta de submenu |
| **Recolhida (fechada)** | `56px` | Somente ícones centralizados + tooltips nativos no hover |

**Handle de toggle:** botão-tab vertical fixo na borda direita da gaveta, centrado em `50vh`. No estado expandido exibe `◄` ("recolher"); no estado recolhido exibe `►` ("expandir"). Único ponto de controle da abertura/fechamento.

---

## 1. TOKENS DE DESIGN

Todos os valores a seguir são variáveis CSS definidas em `:root` e sobrescritas por `[data-theme="escuro"]`. Nenhum valor deve ser codificado ("hardcoded") fora dos tokens.

```css
/* ─── Superfícies ─── */
--rail:          #0C1320   /* fundo da gaveta */
--surface:       #161E2C   /* superfície de itens e handle */
--surface-2:     #1E2838   /* superfície secundária (hover alternativo) */
--sec-tint:      #1D2733   /* hover de item */
--border:        #2A3543   /* bordas e separadores */
--border-strong: #3C4A5C   /* borda do handle */

/* ─── Texto ─── */
--tx-1:          #E9EEF6   /* texto forte (hover, label do item ativo) */
--tx-2:          #A6B3C6   /* texto padrão de itens */
--tx-3:          #7E8DA3   /* rótulos de seção, seta de toggle, meta */

/* ─── Ação (única cor de ação do sistema) ─── */
--accent:        #F26511   /* fill do item ativo, dot de status */
--accent-hv:     #FF7A2E   /* hover do item ativo (borda ou glow sutil) */
--on-accent:     #21130A   /* texto sobre fundo laranja — contraste AA */

/* ─── Interação ─── */
--ring:          0 0 0 3px rgba(90,160,255,.50)  /* anel de foco (teclado) */
--shadow:        0 6px 20px rgba(0,0,0,.45)       /* sombra do handle */
--t:             .18s       /* transição padrão */
--t-slow:        .25s       /* transição de largura (gaveta) */

/* ─── Tipografia ─── */
--sans:   "IBM Plex Sans", system-ui, sans-serif
--mono:   "IBM Plex Mono", ui-monospace, monospace

/* ─── Geometria ─── */
--radius-md:     8px    /* raio dos itens e handle (lado externo) */
--radius-sm:     4px    /* raio de elementos internos */

/* ─── Sidebar-specific ─── */
--sidebar-w-open:       220px
--sidebar-w-closed:      56px
--sidebar-item-h:        40px    /* altura mínima de item (área de toque WCAG) */
--sidebar-handle-w:      16px
--sidebar-handle-h:      48px
--sidebar-transition:    width var(--t-slow) cubic-bezier(.4,0,.2,1)
```

---

## 2. ANATOMIA VISUAL

### 2.1 Estado Expandido (220px)

```
┌─────────────────────────────────────┬────┐
│ [LOGO FlowNC 22px altura]           │    │
├─────────────────────────────────────│    │
│  [DB]  Dashboard                    │    │
│                                     │    │
│  EDIÇÃO ──────────────────────────  │ ◄  │  ← handle centrado em 50vh
│  [LT]  Edições em Lote  ███████████ │    │    seta = "recolher"
│  [ED]  Editor 2D              ●     │    │
│  [VL]  Verificador em Lote          │    │
│                                     │    │
│  FERRAMENTAS ─────────────────────  │    │
│  [CM]  Calc. Massa          (dim)   │    │
│  [CT]  Calc. Trig.          (dim)   │    │
│  [CP]  Calc. de Parâmetros  (dim)   │    │
│  [CA]  Conversão de Arquivo (dim)   │    │
│  [TB]  Tabelas           ►  (dim)   │    │
│                                     │    │
│  REFERÊNCIA ──────────────────────  │    │
│  [BI]  Biblioteca de Código ISO(dim)│    │
│                                     │    │
├─────────────────────────────────────│    │
│  [PF]  Conta / Perfil               │    │  ← rodapé sticky
└─────────────────────────────────────┴────┘
  ←────────── 220px ──────────────→ ←16px→
```

### 2.2 Estado Recolhido (56px)

```
┌──────┬────┐
│ [DB] │    │
│      │    │
│ [LT] │ ►  │  ← handle: seta = "expandir"
│ [ED] │    │  ← dot de status persiste (posição: absolute top-right do ícone)
│ [VL] │    │
│ ──── │    │
│ [CM] │    │  ← desabilitados mantêm opacity: 0.45
│ [CT] │    │
│ [CP] │    │
│ [CA] │    │
│ [TB] │    │
│ ──── │    │
│ [BI] │    │
│ ──── │    │
│ [PF] │    │  ← somente ícone/avatar
└──────┴────┘
 ←40px→←16px→
```

> **Nota visual:** O item ativo (`LT`) mantém o fill laranja mesmo no estado recolhido — o fundo do container do ícone recebe `background: --accent`.

---

## 3. DESIGN ATÔMICO — 5 CAMADAS

---

### ■ CAMADA 1 — ÁTOMOS

> Unidades indivisíveis. Cada átomo possui propriedades únicas derivadas dos tokens. Não exercem função sozinhos — só ganham vida em combinação.

---

#### A.01 · Ícone Funcional `nav-icon`

Representação visual abreviada de cada funcionalidade. O sistema FlowNC usa um conjunto nomeado e monocromático: **2 letras maiúsculas em fonte monoespaciada**. Não utiliza emoji, ícones externos (Font Awesome, Lucide etc.) ou SVG decorativo.

**Catálogo de ícones — Gaveta:**

| Código | Funcionalidade | Seção |
|--------|---------------|-------|
| `DB`   | Dashboard | (raiz) |
| `LT`   | Edições em Lote | EDIÇÃO |
| `ED`   | Editor 2D | EDIÇÃO |
| `VL`   | Verificador em Lote | EDIÇÃO |
| `CM`   | Calc. Massa | FERRAMENTAS |
| `CT`   | Calc. Trig. | FERRAMENTAS |
| `CP`   | Calc. de Parâmetros | FERRAMENTAS |
| `CA`   | Conversão de Arquivo | FERRAMENTAS |
| `TB`   | Tabelas | FERRAMENTAS |
| `BI`   | Biblioteca de Código ISO | REFERÊNCIA |
| `PF`   | Perfil / Conta | (rodapé) |

**Especificação:**
```css
.nav-icon {
  font: 700 10px/1 var(--mono);
  color: var(--tx-3);
  width: 20px;
  height: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex: none;
  letter-spacing: .04em;
  text-transform: uppercase;
  transition: color var(--t);
  /* acessibilidade */
  aria-hidden: true; /* sempre oculto de leitores de tela */
}

/* estados contextuais (herdados do item pai) */
.nav-item:hover .nav-icon         { color: var(--tx-1); }
.nav-item--active .nav-icon       { color: var(--on-accent); }
.nav-item--disabled .nav-icon     { color: var(--tx-3); opacity: .45; }
```

---

#### A.02 · Rótulo de Item `nav-label`

Texto legível que acompanha o ícone no estado expandido. **Desaparece completamente** no estado recolhido — não usa truncamento, mas colapso de largura via transição.

```css
.nav-label {
  font: 600 13px/1 var(--sans);
  color: var(--tx-2);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: opacity var(--t), visibility var(--t);
}

/* estado recolhido */
.sidebar--collapsed .nav-label {
  opacity: 0;
  visibility: hidden;
  width: 0;
  pointer-events: none;
}

/* estados contextuais */
.nav-item:hover     .nav-label { color: var(--tx-1); }
.nav-item--active   .nav-label { color: var(--on-accent); font-weight: 700; }
.nav-item--disabled .nav-label { opacity: .45; }
```

---

#### A.03 · Dot de Status `nav-status-dot`

Ponto circular que indica atividade em segundo plano ou dado não salvo em um item. **Persiste em ambos os estados** da gaveta (posição ajustada).

```css
.nav-status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent);
  flex: none;
  /* estado expandido: empurra para direita */
  margin-left: auto;
}

/* estado recolhido: posição absoluta sobre o ícone */
.sidebar--collapsed .nav-status-dot {
  position: absolute;
  top: 6px;
  right: 6px;
  margin-left: 0;
}
```

**HTML:**
```html
<span class="nav-status-dot" role="status" aria-label="Editor 2D com atividade em andamento"></span>
```

---

#### A.04 · Rótulo de Seção `nav-section-label`

Título de agrupamento. Não é clicável e não possui hover. **Oculto no estado recolhido.**

```css
.nav-section-label {
  font: 700 10px/1.4 var(--sans);
  letter-spacing: .08em;
  text-transform: uppercase;
  color: var(--tx-3);
  padding: 8px 10px 4px;
  display: block;
  user-select: none;
}

.sidebar--collapsed .nav-section-label {
  display: none;
}
```

---

#### A.05 · Indicador de Submenu `nav-submenu-arrow`

Seta que indica nível de navegação secundário. Rotaciona 90° quando o submenu está aberto. **Oculto no estado recolhido** (submenu abre como flyout lateral nesse caso).

```css
.nav-submenu-arrow {
  font: 700 9px/1 var(--mono);
  color: var(--tx-3);
  margin-left: auto;
  transition: transform var(--t);
  flex: none;
}

.nav-item--submenu[aria-expanded="true"] .nav-submenu-arrow {
  transform: rotate(90deg);
}

.sidebar--collapsed .nav-submenu-arrow {
  display: none;
}
```

---

#### A.06 · Separador `nav-separator`

Linha horizontal decorativa entre grupos de seção.

```css
.nav-separator {
  height: 1px;
  background: var(--border);
  margin: 6px 0;
  border: none;
}
```

**HTML:**
```html
<hr class="nav-separator" role="separator" aria-hidden="true" />
```

---

#### A.07 · Botão Toggle Handle `sidebar-toggle`

**O átomo central desta especificação.** Tab vertical fixo na borda direita da gaveta, centrado em `50vh`. Único controle de abertura/fechamento da gaveta.

```css
.sidebar-toggle {
  /* posicionamento */
  position: fixed;
  top: 50vh;
  transform: translateY(-50%);
  left: var(--sidebar-w-open); /* atualizado por JS ou CSS custom property */
  z-index: 101;
  transition: left var(--t-slow) cubic-bezier(.4,0,.2,1);

  /* dimensões */
  width: var(--sidebar-handle-w);   /* 16px */
  height: var(--sidebar-handle-h);  /* 48px */

  /* aparência */
  background: var(--surface);
  border: 1px solid var(--border-strong);
  border-left: none;            /* funde com a borda direita da gaveta */
  border-radius: 0 var(--radius-md) var(--radius-md) 0;
  box-shadow: var(--shadow);

  /* conteúdo */
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  padding: 0;

  /* interação */
  transition:
    left var(--t-slow) cubic-bezier(.4,0,.2,1),
    background var(--t);
}

/* estados */
.sidebar-toggle:hover  { background: var(--sec-tint); }
.sidebar-toggle:focus  { outline: none; box-shadow: var(--ring), var(--shadow); }
.sidebar-toggle:active { background: var(--border); }

/* ícone interno */
.sidebar-toggle::before {
  font: 700 8px/1 var(--mono);
  color: var(--tx-3);
  transition: color var(--t), transform var(--t);
  content: "◄";                 /* estado expandido: "recolher" */
}
.sidebar-toggle:hover::before { color: var(--tx-1); }

/* estado recolhido */
.sidebar--collapsed .sidebar-toggle {
  left: var(--sidebar-w-closed);  /* 56px */
}
.sidebar--collapsed .sidebar-toggle::before {
  content: "►";                 /* estado recolhido: "expandir" */
}
```

**HTML:**
```html
<button
  class="sidebar-toggle"
  type="button"
  aria-expanded="true"
  aria-controls="sidebar-nav"
  aria-label="Recolher menu de navegação"
  title="Recolher menu"
>
  <!-- ícone via ::before -->
</button>
```

---

### ■ CAMADA 2 — MOLÉCULAS

> Combinações funcionais de átomos que formam unidades interativas completas. Cada molécula resolve **um único problema** (princípio da responsabilidade única).

---

#### M.01 · Item de Navegação Padrão `nav-item`

**Composição:** A.01 (ícone) + A.02 (rótulo)

```css
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-md);
  min-height: var(--sidebar-item-h);   /* 40px — mínimo WCAG */
  cursor: pointer;
  color: var(--tx-2);
  text-decoration: none;
  position: relative;
  transition: background var(--t), color var(--t);
  margin-bottom: 2px;
}

.nav-item:hover { background: var(--sec-tint); color: var(--tx-1); }
.nav-item:focus { outline: none; box-shadow: var(--ring); }

/* estado recolhido: centraliza e quadra */
.sidebar--collapsed .nav-item {
  padding: 0;
  width: 40px;
  height: 40px;
  margin: 0 auto 2px;
  justify-content: center;
}
```

---

#### M.02 · Item Ativo `nav-item--active`

**Composição:** M.01 + estado ativo

Apenas **um** item pode estar ativo por vez. Item ativo não dispara nova navegação ao ser clicado.

```css
.nav-item--active {
  background: var(--accent);
  color: var(--on-accent);
}
.nav-item--active:hover { background: var(--accent-hv); }
.nav-item--active .nav-icon  { color: var(--on-accent); }
.nav-item--active .nav-label { color: var(--on-accent); font-weight: 700; }

/* estado recolhido: mantém fill laranja no ícone */
.sidebar--collapsed .nav-item--active {
  background: var(--accent);
}
```

**HTML:**
```html
<a href="/lote" class="nav-item nav-item--active"
   aria-current="page" tabindex="0">
  <span class="nav-icon" aria-hidden="true">LT</span>
  <span class="nav-label">Edições em Lote</span>
</a>
```

---

#### M.03 · Item com Status `nav-item--status`

**Composição:** M.01 + A.03 (dot de status)

```html
<a href="/editor" class="nav-item nav-item--status" title="Editor 2D">
  <span class="nav-icon" aria-hidden="true">ED</span>
  <span class="nav-label">Editor 2D</span>
  <span class="nav-status-dot"
        role="status"
        aria-label="Editor 2D — atividade em andamento">
  </span>
</a>
```

---

#### M.04 · Item Desabilitado `nav-item--disabled`

**Composição:** M.01 + estado desabilitado

> **Regra UX:** itens desabilitados **nunca** são ocultados. A presença comunica o roadmap e capacidade do sistema. Tooltip explica o motivo.

```css
.nav-item--disabled {
  opacity: .45;
  cursor: not-allowed;
  pointer-events: none;
}
```

**HTML:**
```html
<span class="nav-item nav-item--disabled"
      aria-disabled="true"
      tabindex="-1"
      title="Disponível em breve">
  <span class="nav-icon" aria-hidden="true">CM</span>
  <span class="nav-label">Calc. Massa</span>
</span>
```

---

#### M.05 · Item com Submenu `nav-item--submenu`

**Composição:** M.01 + A.05 (indicador de submenu)

**Comportamento dual:**
- Estado expandido → abre acordeão inline (lista de subitens abaixo)
- Estado recolhido → abre flyout lateral (overlay à direita da gaveta)

```html
<button class="nav-item nav-item--submenu nav-item--disabled"
        aria-expanded="false"
        aria-controls="submenu-tabelas"
        aria-disabled="true"
        tabindex="-1"
        title="Tabelas — Disponível em breve">
  <span class="nav-icon" aria-hidden="true">TB</span>
  <span class="nav-label">Tabelas</span>
  <span class="nav-submenu-arrow" aria-hidden="true">►</span>
</button>
<ul id="submenu-tabelas" role="list" hidden>
  <!-- subitens aqui -->
</ul>
```

---

#### M.06 · Grupo de Seção `nav-section`

**Composição:** A.04 (label de seção) + A.06 (separador) + N × (M.01–M.05)

```html
<li role="none">
  <nav role="group" aria-label="Edição" class="nav-section">
    <span class="nav-section-label" aria-hidden="true">EDIÇÃO</span>
    <ul role="list" class="nav-section__list">
      <!-- itens da seção -->
    </ul>
  </nav>
</li>
```

---

#### M.07 · Rodapé da Gaveta `nav-footer`

**Composição:** A.06 (separador) + avatar/ícone + rótulo de conta

Posicionado ao fundo via `margin-top: auto` (gaveta usa `flex-direction: column`).

```css
.nav-footer {
  margin-top: auto;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 10px;
  border-top: 1px solid var(--border);
}

.nav-footer__avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--border);
  flex: none;
}

.sidebar--collapsed .nav-footer {
  justify-content: center;
  padding: 12px 0;
}
.sidebar--collapsed .nav-footer__info { display: none; }
```

---

### ■ CAMADA 3 — ORGANISMOS

> Componentes completos e autossuficientes que formam seções distintas e reutilizáveis da interface.

---

#### O.01 · Gaveta Expandida `sidebar sidebar--expanded`

**Composição:** [Logo] + M.06 × 4 grupos + O.03 Handle + M.07 Rodapé

```css
.sidebar {
  /* layout */
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  width: var(--sidebar-w-open);
  z-index: 100;

  /* aparência */
  background: var(--rail);
  border-right: 1px solid var(--border);

  /* conteúdo */
  display: flex;
  flex-direction: column;
  padding: 8px 6px;
  overflow-y: auto;
  overflow-x: hidden;

  /* transição */
  transition: var(--sidebar-transition);
}

/* scrollbar discreta */
.sidebar::-webkit-scrollbar       { width: 4px; }
.sidebar::-webkit-scrollbar-track { background: transparent; }
.sidebar::-webkit-scrollbar-thumb { background: var(--border); border-radius: 99px; }
```

**HTML base (estrutura completa):**
```html
<aside id="sidebar-nav" class="sidebar" role="navigation"
       aria-label="Navegação principal">

  <!-- Logo -->
  <div class="sidebar__brand">
    <img src="/assets/brand/logo_flownc.png" alt="FlowNC" height="22" />
  </div>

  <!-- Navegação -->
  <ul role="list" class="sidebar__nav">

    <!-- Item raiz (sem seção) -->
    <li role="none">
      <a href="/dashboard" class="nav-item" title="Dashboard">
        <span class="nav-icon" aria-hidden="true">DB</span>
        <span class="nav-label">Dashboard</span>
      </a>
    </li>

    <!-- Grupo EDIÇÃO -->
    <li role="none">
      <nav role="group" aria-label="Edição" class="nav-section">
        <span class="nav-section-label" aria-hidden="true">EDIÇÃO</span>
        <ul role="list">
          <li role="none">
            <a href="/lote" class="nav-item nav-item--active"
               aria-current="page" title="Edições em Lote">
              <span class="nav-icon" aria-hidden="true">LT</span>
              <span class="nav-label">Edições em Lote</span>
            </a>
          </li>
          <li role="none">
            <a href="/editor" class="nav-item nav-item--status"
               title="Editor 2D">
              <span class="nav-icon" aria-hidden="true">ED</span>
              <span class="nav-label">Editor 2D</span>
              <span class="nav-status-dot" role="status"
                    aria-label="Editor 2D — atividade em andamento"></span>
            </a>
          </li>
          <li role="none">
            <a href="/verificador" class="nav-item" title="Verificador em Lote">
              <span class="nav-icon" aria-hidden="true">VL</span>
              <span class="nav-label">Verificador em Lote</span>
            </a>
          </li>
        </ul>
      </nav>
    </li>

    <hr class="nav-separator" aria-hidden="true" />

    <!-- Grupo FERRAMENTAS -->
    <li role="none">
      <nav role="group" aria-label="Ferramentas" class="nav-section">
        <span class="nav-section-label" aria-hidden="true">FERRAMENTAS</span>
        <ul role="list">
          <li role="none">
            <span class="nav-item nav-item--disabled"
                  aria-disabled="true" tabindex="-1"
                  title="Calc. Massa — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">CM</span>
              <span class="nav-label">Calc. Massa</span>
            </span>
          </li>
          <li role="none">
            <span class="nav-item nav-item--disabled"
                  aria-disabled="true" tabindex="-1"
                  title="Calc. Trig. — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">CT</span>
              <span class="nav-label">Calc. Trig.</span>
            </span>
          </li>
          <li role="none">
            <span class="nav-item nav-item--disabled"
                  aria-disabled="true" tabindex="-1"
                  title="Calc. de Parâmetros — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">CP</span>
              <span class="nav-label">Calc. de Parâmetros</span>
            </span>
          </li>
          <li role="none">
            <span class="nav-item nav-item--disabled"
                  aria-disabled="true" tabindex="-1"
                  title="Conversão de Arquivo — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">CA</span>
              <span class="nav-label">Conversão de Arquivo</span>
            </span>
          </li>
          <li role="none">
            <button class="nav-item nav-item--submenu nav-item--disabled"
                    type="button" aria-expanded="false"
                    aria-controls="submenu-tabelas"
                    aria-disabled="true" tabindex="-1"
                    title="Tabelas — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">TB</span>
              <span class="nav-label">Tabelas</span>
              <span class="nav-submenu-arrow" aria-hidden="true">►</span>
            </button>
            <ul id="submenu-tabelas" role="list" hidden></ul>
          </li>
        </ul>
      </nav>
    </li>

    <hr class="nav-separator" aria-hidden="true" />

    <!-- Grupo REFERÊNCIA -->
    <li role="none">
      <nav role="group" aria-label="Referência" class="nav-section">
        <span class="nav-section-label" aria-hidden="true">REFERÊNCIA</span>
        <ul role="list">
          <li role="none">
            <span class="nav-item nav-item--disabled"
                  aria-disabled="true" tabindex="-1"
                  title="Biblioteca de Código ISO — Disponível em breve">
              <span class="nav-icon" aria-hidden="true">BI</span>
              <span class="nav-label">Biblioteca de Código ISO</span>
            </span>
          </li>
        </ul>
      </nav>
    </li>

  </ul><!-- /sidebar__nav -->

  <!-- Rodapé -->
  <footer class="nav-footer">
    <span class="nav-footer__avatar" role="img" aria-label="Avatar do usuário"></span>
    <span class="nav-footer__info">
      <span class="nav-footer__name">Conta</span>
      <span class="nav-footer__role">Operador</span>
    </span>
  </footer>

</aside>

<!-- Handle de toggle (fora do aside, irmão no DOM) -->
<button
  class="sidebar-toggle"
  type="button"
  aria-expanded="true"
  aria-controls="sidebar-nav"
  aria-label="Recolher menu de navegação"
  title="Recolher menu"
></button>
```

---

#### O.02 · Gaveta Recolhida `sidebar sidebar--collapsed`

A mesma estrutura HTML. Apenas a classe `sidebar--collapsed` é adicionada ao `<aside>` e ao `<button>` de toggle via JavaScript.

```css
.sidebar--collapsed {
  width: var(--sidebar-w-closed);  /* 56px */
}
```

Todas as adaptações visuais (ocultar rótulos, centralizar ícones, reposicionar dot, etc.) são controladas pelo seletor descendente `.sidebar--collapsed .elemento`.

---

#### O.03 · Handle de Toggle `sidebar-toggle`

Especificado completo no Átomo A.07. Como organismo, encapsula o botão como peça independente posicionada em `position: fixed` — não é filho do `<aside>`, por isso não sofre colapso junto com a gaveta.

---

### ■ CAMADA 4 — TEMPLATES

> Estruturas de página que posicionam organismos em um layout. Definem a arquitetura de conteúdo, não o conteúdo final.

---

#### T.01 · Layout com Gaveta Expandida

```
┌────────────────────────────────────────────────────────────┐
│  [O.01 SIDEBAR: 220px, position: fixed]                    │
│  ← borda esquerda da viewport                              │
│                                                            │
│                    [ÁREA DE CONTEÚDO PRINCIPAL]            │
│                    margin-left: 220px                      │
│                    min-height: 100vh                       │
│                                                            │
│  [O.03 HANDLE: position: fixed, left: 220px, top: 50vh]   │
└────────────────────────────────────────────────────────────┘
```

```css
/* Token global no <html> ou <body> */
:root { --sidebar-w: var(--sidebar-w-open); }

.main-content {
  margin-left: var(--sidebar-w);
  transition: margin-left var(--t-slow) cubic-bezier(.4,0,.2,1);
  min-height: 100vh;
  padding: 24px 32px;
}
```

---

#### T.02 · Layout com Gaveta Recolhida

```
┌────────────────────────────────────────────────────────────┐
│ [O.02: 56px]                                               │
│ ←borda                                                     │
│            [ÁREA PRINCIPAL — maior espaço útil]            │
│            margin-left: 56px                               │
│                                                            │
│ [O.03: left: 56px]                                         │
└────────────────────────────────────────────────────────────┘
```

```css
:root { --sidebar-w: var(--sidebar-w-closed); }
/* main-content herda a transição automaticamente */
```

---

#### T.03 · Layout Mobile (overlay com scrim)

Em viewports `< 900px`, a gaveta passa de `position: fixed` empurradora para um overlay completo com scrim.

```css
@media (max-width: 899px) {
  .sidebar {
    transform: translateX(-100%);
    transition: transform var(--t-slow) cubic-bezier(.4,0,.2,1);
    z-index: 200;
  }
  .sidebar.is-open {
    transform: translateX(0);
  }
  .sidebar-scrim {
    position: fixed;
    inset: 0;
    background: rgba(4,7,13,.64); /* --scrim */
    z-index: 199;
    display: none;
  }
  .sidebar.is-open ~ .sidebar-scrim { display: block; }
  .main-content { margin-left: 0 !important; }
  .sidebar-toggle { display: none; } /* substituído por botão hamburger no topbar */
}
```

---

### ■ CAMADA 5 — PÁGINAS

> Instâncias concretas dos templates com conteúdo representativo real. Aqui verificamos se o sistema sustenta as variações reais do produto.

---

#### P.01 · Painel · Gaveta Expandida · Item "Edições em Lote" Ativo

- Sidebar 220px visível, fundo `#0C1320`
- "Dashboard" — estado normal, hover funcional
- **"Edições em Lote"** — ativo: fill `#F26511`, texto `#21130A`
- "Editor 2D" — estado normal com dot de status laranja (7px) à direita do rótulo
- "Verificador em Lote" — estado normal
- Seção FERRAMENTAS — 5 itens com `opacity: .45`, cursor `not-allowed`
- "Tabelas" — desabilitado com seta `►` visível
- Seção REFERÊNCIA — 1 item desabilitado
- Rodapé com avatar e rótulo "Conta / Operador"
- Handle `◄` visível em `position: fixed, left: 220px, top: 50vh`
- Conteúdo principal com `margin-left: 220px`

---

#### P.02 · Painel · Gaveta Recolhida

- Sidebar 56px com apenas ícones centralizados
- Ícone `LT` — container 40×40px com `background: var(--accent)`
- Ícone `ED` — dot de status `position: absolute, top: 6px, right: 6px`
- Ícones desabilitados — `opacity: .45`
- Hover em qualquer item mostra `title` (tooltip nativo do browser)
- Handle `►` em `position: fixed, left: 56px, top: 50vh`
- Conteúdo principal avançado para `margin-left: 56px`

---

#### P.03 · Variação — Item "Tabelas" com Submenu Aberto (estado futuro)

Quando habilitado, "Tabelas" expande um acordeão abaixo com os subitens. O `nav-submenu-arrow` rotaciona `90deg`. A gaveta continua funcional normalmente.

---

## 4. COMPORTAMENTO E INTERAÇÃO

### 4.1 Fluxo de Toggle (click no Handle)

```
USUÁRIO CLICA em [sidebar-toggle]
         │
         ▼
Lê data-state ou classe .sidebar--collapsed
         │
    ┌────┴─────┐
    │          │
  expandida  recolhida
    │          │
    ▼          ▼
 adiciona   remove
.sidebar     .sidebar
--collapsed  --collapsed
    │          │
    ▼          ▼
CSS anima    CSS anima
width para   width para
  56px        220px
    │          │
    ▼          ▼
Handle vira  Handle vira
    ►            ◄
    │          │
    ▼          ▼
aria-expanded  aria-expanded
  = "false"     = "true"
    │          │
    ▼          ▼
  salva no   salva no
 localStorage localStorage
```

### 4.2 JavaScript mínimo

```javascript
const sidebar = document.getElementById('sidebar-nav');
const toggle  = document.querySelector('.sidebar-toggle');
const STORAGE_KEY = 'flownc-sidebar-expanded';

function setSidebarState(expanded) {
  sidebar.classList.toggle('sidebar--collapsed', !expanded);
  toggle.setAttribute('aria-expanded', String(expanded));
  toggle.setAttribute('aria-label', expanded ? 'Recolher menu' : 'Expandir menu');
  toggle.title = expanded ? 'Recolher menu' : 'Expandir menu';
  document.documentElement.style.setProperty(
    '--sidebar-w',
    expanded ? 'var(--sidebar-w-open)' : 'var(--sidebar-w-closed)'
  );
  localStorage.setItem(STORAGE_KEY, String(expanded));
}

// Restaurar estado ao carregar
const savedState = localStorage.getItem(STORAGE_KEY);
setSidebarState(savedState !== 'false');

// Toggle ao click
toggle.addEventListener('click', () => {
  const isExpanded = !sidebar.classList.contains('sidebar--collapsed');
  setSidebarState(!isExpanded);
});

// Fechar com Escape (mobile overlay)
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && window.innerWidth < 900) {
    setSidebarState(false);
  }
});
```

### 4.3 Comportamento Responsivo

| Breakpoint | Largura sidebar | Comportamento |
|---|---|---|
| `≥ 1280px` | `220px` (padrão) | Expandida por padrão, estado persiste |
| `900–1279px` | `56px` (padrão) | Recolhida por padrão, toggle manual |
| `< 900px` | `220px` (overlay) | Gaveta vira overlay com scrim `z-index: 200` |

---

## 5. ACESSIBILIDADE — CHECKLIST COMPLETO

### Teclado
| Tecla | Comportamento |
|---|---|
| `Tab` | Percorre todos os itens ativos e o handle |
| `Enter` / `Space` | Ativa item de navegação ou toggle |
| `Escape` | Fecha gaveta (somente em overlay mobile) |
| `Arrow keys` | Opcional: navegação entre itens dentro do `<nav>` |

### ARIA
| Elemento | Atributos obrigatórios |
|---|---|
| `<aside>` | `role="navigation"`, `aria-label="Navegação principal"` |
| Item ativo | `aria-current="page"` |
| Item desabilitado | `aria-disabled="true"`, `tabindex="-1"` |
| Item com submenu | `aria-expanded="true/false"`, `aria-controls="[id do submenu]"` |
| Handle | `aria-expanded="true/false"`, `aria-controls="sidebar-nav"`, `aria-label` |
| Dot de status | `role="status"`, `aria-label="[item] — atividade em andamento"` |
| Ícones | `aria-hidden="true"` (sempre) |
| Labels de seção | `aria-hidden="true"` (a semântica está no `role="group"`) |

### Contraste (WCAG AA mínimo)
| Par de cores | Ratio | Status |
|---|---|---|
| `--tx-2` sobre `--rail` (`#A6B3C6 / #0C1320`) | ≥ 4.5:1 | ✅ |
| `--on-accent` sobre `--accent` (`#21130A / #F26511`) | ≥ 4.5:1 | ✅ |
| `--tx-1` no hover (`#E9EEF6 / #1D2733`) | ≥ 4.5:1 | ✅ |
| `--tx-3` (labels de seção) | ≥ 3:1 (elementos UI) | ✅ |

---

## 6. INVENTÁRIO COMPLETO DOS ITENS

Baseado na imagem de referência. Todos os itens devem ser renderizados, **inclusive os desabilitados**.

| ID | Rótulo | Ícone | Seção | Estado | Indicador extra |
|---|---|---|---|---|---|
| NAV-01 | Dashboard | `DB` | (raiz) | normal | — |
| NAV-02 | Edições em Lote | `LT` | EDIÇÃO | **ativo** | — |
| NAV-03 | Editor 2D | `ED` | EDIÇÃO | normal | dot de status |
| NAV-04 | Verificador em Lote | `VL` | EDIÇÃO | normal | — |
| NAV-05 | Calc. Massa | `CM` | FERRAMENTAS | desabilitado | — |
| NAV-06 | Calc. Trig. | `CT` | FERRAMENTAS | desabilitado | — |
| NAV-07 | Calc. de Parâmetros | `CP` | FERRAMENTAS | desabilitado | — |
| NAV-08 | Conversão de Arquivo | `CA` | FERRAMENTAS | desabilitado | — |
| NAV-09 | Tabelas | `TB` | FERRAMENTAS | desabilitado | seta de submenu `►` |
| NAV-10 | Biblioteca de Código ISO | `BI` | REFERÊNCIA | desabilitado | — |
| NAV-11 | Conta / Perfil | `PF` | (rodapé) | normal | avatar 32px |

---

## 7. REGRAS DE DESIGN — O QUE FAZER E NÃO FAZER

### ✅ FAZER
- Um item ativo por vez; `aria-current="page"` obrigatório
- Handle sempre em `position: fixed, top: 50vh` (segue a viewport, não o scroll)
- Desabilitados visíveis com `opacity: .45` e `cursor: not-allowed`
- `title` em todos os itens no estado recolhido (tooltip nativo)
- Transição `cubic-bezier(.4,0,.2,1)` para abertura/fechamento (curva material)
- Persistir estado em `localStorage`
- Área de toque mínima `40×40px` em todos os itens
- Anel de foco azul `--ring` em todos os interativos
- Scrollbar discreta (4px, `--border`) quando conteúdo ultrapassa a viewport

### ❌ NÃO FAZER
- Roxo ou qualquer cor fora da paleta da marca
- Mais de uma cor de ação (somente `--accent: #F26511` age)
- Ocultar itens desabilitados (presença comunica o roadmap)
- Abrir/fechar gaveta ao hover (somente ao click explícito)
- Gradientes, glow ou sombras decorativas dentro do app
- Ícones externos (Font Awesome, emoji, Lucide) — usar o sistema nomeado
- Raios de canto fora da escala do design system
- Texto truncado no estado expandido (220px é suficiente para todos os rótulos)
- Handle posicionado dentro do `<aside>` (ficaria fora do centro da viewport ao scrollar)
- `pointer-events: none` em itens desabilitados SEM `aria-disabled="true"`

---

## 8. NOMENCLATURA CSS — CLASSES BEM-LIKE

```
sidebar              → organismo: gaveta completa
sidebar--expanded    → modificador: estado aberto (default)
sidebar--collapsed   → modificador: estado fechado

sidebar__brand       → elemento: área do logo
sidebar__nav         → elemento: lista de navegação

nav-section          → molécula: grupo de seção
nav-section-label    → átomo: rótulo de seção
nav-section__list    → elemento: lista de itens da seção

nav-separator        → átomo: separador

nav-item             → molécula: item de navegação
nav-item--active     → modificador: item ativo
nav-item--disabled   → modificador: item desabilitado
nav-item--status     → modificador: item com dot de status
nav-item--submenu    → modificador: item com filhos

nav-icon             → átomo: ícone funcional
nav-label            → átomo: rótulo de item
nav-status-dot       → átomo: dot de status
nav-submenu-arrow    → átomo: seta de submenu

nav-footer           → molécula: rodapé da gaveta
nav-footer__avatar   → elemento: avatar do usuário
nav-footer__info     → elemento: dados textuais do usuário
nav-footer__name     → elemento: nome/conta
nav-footer__role     → elemento: papel/função

sidebar-toggle       → organismo/átomo: handle de toggle (fora do aside)
```

---

## 9. CHECKLIST DE ENTREGA

Antes de considerar o componente pronto para produção:

**Visual**
- [ ] 11 itens inventariados renderizados corretamente em todos os estados
- [ ] Handle visível e centrado em `50vh` nos dois estados da gaveta
- [ ] Transição de largura suave sem "flash" ou "jump" de conteúdo
- [ ] Tipografia IBM Plex Sans / Mono nos pesos corretos
- [ ] Cores exclusivamente via tokens CSS (sem valores hardcoded)
- [ ] Dot de status reposicionado corretamente no estado recolhido

**Interação**
- [ ] Click no handle alterna estado corretamente
- [ ] Estado persiste após reload (localStorage)
- [ ] Item ativo não dispara nova navegação ao click
- [ ] Tooltip (`title`) visível em hover nos itens do estado recolhido
- [ ] Submenu de "Tabelas" pronto para ser habilitado (estrutura HTML no DOM)
- [ ] Transição `cubic-bezier(.4,0,.2,1)` em `width` e `margin-left`

**Acessibilidade**
- [ ] Navegação completa via Tab (sem itens inacessíveis)
- [ ] Enter/Space ativa itens e toggle
- [ ] Escape fecha em mobile overlay
- [ ] `aria-current`, `aria-expanded`, `aria-disabled` implementados
- [ ] Todos os `nav-icon` com `aria-hidden="true"`
- [ ] Leitor de tela anuncia mudança de estado do handle

**Responsivo**
- [ ] Estado correto em `≥ 1280px`, `900–1279px` e `< 900px`
- [ ] Overlay com scrim funcional em mobile
- [ ] Conteúdo principal (`margin-left`) anima junto com a gaveta

---

*Documento gerado com base na imagem de referência (gaveta do FlowNC), no design-system.html e nos princípios do Design Atômico (Brad Frost, 2013). Use este documento como prompt de especificação para IA geradora de código ou como briefing direto para time de desenvolvimento front-end.*
