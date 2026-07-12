# Especificação do Design System (Fase 3)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Especificação de componentes e tokens de interface consolidada.
> **Foco:** Paridade estrita com o Design System v4.0.0 do FlowNC.

---

## 1. Tokens de Estilo e Fundações Reutilizados

### 1.1 Cores
- **Ação Principal:** Laranja `#E85D04` / `#F26511` (`--accent`), texto escuro `#21130A` (`--on-accent`).
- **Marca e Foco:** Azul `--brand-blue` (`#2E6BE6`), anel de foco `--ring`.
- **Fundo da Interface:** Claro neutro `#E8ECF4` (padrão de produção do painel offline).
- **Semânticos:**
  - Sucesso: Verde `--ok` (`#10B981` ou equivalente)
  - Atenção: Âmbar/Amarelo `--warn` (`#F59E0B` ou equivalente)
  - Erro: Vermelho `--err` (`#EF4444` ou equivalente)

### 1.2 Tipografia
- **IBM Plex Sans (Locais):** Textos de botões, formulários, rótulos e títulos da barra lateral. Pesos: 400, 600, 700.
- **IBM Plex Mono (Locais):** Nomes de arquivos, numerações de ferramentas (T), compensações (H), valores de RPM e visualização de G-code.

### 1.3 Espaçamentos e Raios
- **Escala de Gaps:** Gaps de `8px`, `12px` e `16px` para agrupamentos e controles internos da gaveta.
- **Raios de Canto:** `4px` para inputs e botões secundários, `8px` para cartões e containers de grupos.

---

## 2. Novos Componentes de Layout e Estrutura

### 2.1 Sub-barra Lateral de Offsets (`.offset-sidebar`)
Barra vertical localizada à esquerda da tabela de programas, alinhada com o menu lateral `.sbnav`.
- **CSS Estrutural:**
  ```css
  .offset-sidebar {
    width: 200px;
    border-right: 1px solid var(--border-color);
    background: var(--bg-surface);
    display: flex;
    flex-direction: column;
    padding: 16px 12px;
    gap: 8px;
    overflow-y: auto;
  }
  ```
- **Cards de Ponto Zero (`.offset-card`):**
  - Cartão compacto interativo. Altura fixa de `44px` (padrão de botão do DS).
  - Estados:
    - **Normal:** Fundo transparente, borda sutil, texto em cinza. Hover adiciona fundo sutil `--bg-hover`.
    - **Ativo (`.active`):** Borda esquerda de `3px solid var(--accent)`, fundo destacado em laranja suave ou cinza claro, texto principal e número em destaque.
  - Estrutura interna: Flexbox horizontal com o nome do offset (ex. `G54`) à esquerda em negrito, e a contagem de arquivos (ex. `15`) à direita em pílula neutra.

### 2.2 Divisores e Cabeçalhos de Grupo (`.offset-group-hd`)
Linhas que dividem a tabela do explorer por grupos de ponto zero.
- **CSS Estrutural:**
  ```css
  .offset-group-hd {
    display: flex;
    align-items: center;
    padding: 12px 16px;
    background: var(--bg-group-hd);
    border-bottom: 1px solid var(--border-color);
    border-top: 1px solid var(--border-color);
    gap: 12px;
    user-select: none;
    position: sticky;
    top: 0;
    z-index: 10;
  }
  ```
- **Elementos Internos:**
  - Chevron indicador de colapso `.group-toggle` (ícone rotativo).
  - Título do grupo (ex: `G54 — 15 programas`) em negrito IBM Plex Sans.
  - Ações no canto direito: Botão rápido de importação `📁+` (`.btn.iconly.sm`) e botão fantasma `Adicionar` (`.btn.ghost`).

---

## 3. Controles Internos da Gaveta Inline (`.exprow-expand`)

A gaveta inline adota o layout em seções verticais estruturadas com espaçamento regular de `16px`.

### 3.1 Barra de Seleção de Ponto Zero (`.offset-selector-bar`)
- Uma fileira de botões pequenos e quadrados alinhados horizontalmente:
  ```css
  .offset-btn-group {
    display: flex;
    gap: 4px;
  }
  .offset-btn-group .btn-offset {
    width: 36px;
    height: 36px;
    padding: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 600;
  }
  ```
- O botão do grupo atual tem a classe `.on` (laranja `--accent` com `--on-accent`).

### 3.2 Controles de Ferramenta (T) & Compensação (H) Lado a Lado
- Dois campos de formulário alinhados usando flexbox horizontal, com inputs numéricos compactos (`height: 36px`, largura fixa de `70px`).
- Rótulos discretos posicionados acima ou ao lado.

### 3.3 Grupo de Rádio de Refrigeração (`.radio-segb`)
- Layout segmentado horizontal:
  ```css
  .radio-segb {
    display: flex;
    border: 1px solid var(--border-color);
    border-radius: 4px;
    overflow: hidden;
  }
  .radio-segb__btn {
    flex: 1;
    height: 36px;
    border: none;
    background: transparent;
    cursor: pointer;
    font-family: var(--font-sans);
    font-weight: 600;
    font-size: 13px;
    transition: background var(--t);
  }
  .radio-segb__btn.active {
    background: var(--accent);
    color: var(--on-accent);
  }
  ```

### 3.4 Bloco de Rotação de Programa
- Um toggle switch (`.toggle-switch`) que ativa/desativa a opção.
- Um contêiner deslizante `.rotation-fields` (com `max-height` e `transition` de altura) que revela os campos de Ângulo (input de número) e Sentido (botões "Direita" e "Esquerda").
