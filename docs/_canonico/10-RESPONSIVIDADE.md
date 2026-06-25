# Dimensionamento e Responsividade — FlowNC

> **Alinhado ao contrato** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026). Os valores abaixo descrevem o que o mockup-contrato **de fato implementa**; onde este doc divergir do mockup, **o mockup vence**.

status: **implementado no contrato visual** · casca de viewport cheia · conteúdo travado em **1240px** (`--maxw`) centralizado · 3 breakpoints (**1500 / 1280 / 1080**)
escopo: regra de tamanho/adaptação da interface — derivada do mockup-contrato; o app (`flownc/`) é sincronizado a ela.

---

## 1. Modelo do contrato (como o mockup se comporta)

A interface é uma **casca de viewport cheia**: `.app{height:100vh;overflow:hidden}`. A **página nunca rola** — quando há excesso, a rolagem acontece **dentro dos painéis** (lista de programas, editor), nunca no documento inteiro. Topo (`--h-top:54px`) e rodapé/barra de ação (`--h-bottom:72px`) são fixos; o miolo ocupa o resto.

O **conteúdo é travado e centralizado**, não fluido até a borda:
- `--maxw:1240px` — largura máxima da área de conteúdo.
- `--gutter:max(20px, calc((100% - 1240px)/2))` — folga lateral aplicada via `padding-inline:var(--gutter)` no topo e nas zonas roláveis. Em telas largas, o excedente vira margem; em telas estreitas, cai para o piso de **20px**.

*(Termos: `@media` = regra CSS que muda o layout conforme o tamanho da tela; `100vh` = altura inteira da janela; "px" = pixel.)*

---

## 2. Dados de referência (resoluções reais de desktop)

Participação mundial de resoluções em **desktop** (Statcounter / Statista, 2024–2025):

| Resolução      | Participação | Observação |
|----------------|--------------|------------|
| **1920×1080**  | ~19–23%      | A mais comum. **Alvo principal**. |
| **1536×864**   | ~8%          | 1080p com **zoom de 125%** do Windows (comum em notebook). |
| **1366×768**   | ~7–14%       | Notebooks/monitores básicos e 19" econômicos. **Piso de largura.** |
| **1440×900**   | ~3–7%        | 19"/20" widescreen (16:10). |
| **2560×1440**  | ~3–8%        | Monitores grandes, em crescimento. |
| **3840×2160**  | ~3–4%        | 4K. |
| **1280×1024**  | pequena      | 19" antigo (5:4) — largura 1280, bastante altura. |

**Leitura para o FlowNC:** operadores usam **19" (1280–1366 de largura, 768–1024 de altura)** — esse é o **piso** que não pode quebrar. A máquina de configuração tende a **1920×1080** — o **alvo**. Telas grandes (2560/4K) são minoria; o visual não pode "esticar feio" nelas — daí o cap de conteúdo.

---

## 3. Resoluções de referência (matriz de projeto e teste)

| Papel | Resolução | O que garantir |
|-------|-----------|----------------|
| **Piso (não pode quebrar)** | **1280×768** (cobre 1280×1024, 1366×768 e o efetivo 1536×864) | Nada cortado, sem rolagem horizontal, rolagem vertical só dentro das listas. |
| **Alvo (otimizar)** | **1920×1080** | Conteúdo a 1240px centralizado; tudo visível sem rolar a página. |
| **Teto (não esticar feio)** | **2560×1440 e 3840×2160** | Conteúdo limitado a 1240px; margem sobrando é **intencional** (leitura), não desperdício. |

Altura útil real no piso ≈ **700px** (768 menos a barra de tarefas). É a restrição mais apertada — guia a estratégia de altura (§4.2).

---

## 4. Estratégia (como está no contrato)

### 4.1 Largura — travada e centralizada
- Área de conteúdo limitada a **`--maxw:1240px`**, centralizada pelo **`--gutter`** (folga lateral que cresce com a tela e tem piso de 20px).
- Efeito por tela:
  - **1366px** → conteúdo ~1240px, folga lateral mínima.
  - **1920px** → conteúdo trava em 1240px; o restante vira **margem confortável** dos dois lados.
  - **2560/4K** → mesmo cap de 1240px, centralizado. A margem é **proposital**: esticar um layout de duas zonas para 2560px deixaria os controles largos demais e cansativos de ler.

> 🔧 Se no futuro o alvo passar a ser monitor grande, o ajuste é subir `--maxw` (e a fórmula do `--gutter` acompanha). Hoje o contrato fixa **1240px**.

### 4.2 Altura — viewport cheia, sem rolagem de página
- `.app` ocupa **`height:100vh`** com `overflow:hidden`: o documento não rola.
- Topo (54px) e barra de ação inferior (72px) são fixos; a rolagem, quando há, é **interna aos painéis** (lista de programas, editor G-code).
- No piso (~700px de altura útil): topo, títulos e barra de ação cabem; só a **lista longa rola internamente**. Nada é cortado nem sai da tela.

### 4.3 Tabela de programas (Explorer) — colunas que se adaptam
A grade do Explorer **descarta colunas** conforme aperta, preservando nome + ações:
- **largo:** `32px` (caixa) · `nome + chips inline` · `modificado` · `tamanho` · `ação` (40px).
- **≤1280px:** some a coluna **Tamanho**.
- **≤1080px:** some também a coluna **Data**.

### 4.4 Espaçamento
- Em **≤1500px**, paddings verticais do editor de lote e da lista encolhem (`--sp-12`) e topo/barra de resumo vão a `--sp-16` — ganha-se área útil sem trocar os tokens (consistência).

### 4.5 Pontos de adaptação (breakpoints) — os 3 do contrato
| Faixa | Largura | O que muda |
|-------|---------|------------|
| **≤ 1500px** | compacta | Paddings verticais menores (lote-editor, lista); topo/resumo a `--sp-16`. |
| **≤ 1280px** | aperta | Explorer perde a coluna **Tamanho**; chip de pasta limita a 200px. |
| **≤ 1080px** | mínima | Explorer perde a coluna **Data**; *breadcrumb* do topo some. |

> O design system (`03-DESIGN-SYSTEM.html`) replica esses breakpoints e adiciona um de **900px** só para a grade do próprio catálogo (não é regra do app).

---

## 5. Como cada exigência é atendida

| Exigência | Como é garantida |
|-----------|------------------|
| Aproveitar **altura** | Casca `100vh`, topo/barra fixos, miolo ocupa o resto (4.2). |
| Sem **áreas vazias feias** | Conteúdo 1240px centralizado; em telas grandes a margem é leitura proposital (4.1). |
| Componentes **não cortados** | Colunas do Explorer caem em vez de espremer; rolagem interna, não corte (4.2, 4.3). |
| Componentes **não ultrapassam a tela** | `overflow:hidden` na casca; nada vaza (4.2). |
| Layout **não quebra** entre resoluções | 3 breakpoints definidos e testados na matriz do §3 (4.5). |
| Sem **rolagem horizontal** | Gutter com piso de 20px; conteúdo nunca mais largo que a janela. |
| **Rolagem vertical** minimizada | Página não rola; só listas internas rolam (4.2). |

---

## 6. Sincronia com o app (FASE 2)

O equivalente no PySide6: janela com `minimumSize ≈ 1280×720`, layouts que expandem (size policies), `QScrollArea` **só** nos painéis (lista de programas, editor), barra de ação fixa na base, e high-DPI/zoom do Windows tratado pelo Qt. O conteúdo central espelha o cap de 1240px do mockup. Sem largura fixa de "carta". Divergência app × mockup = dívida de sincronia a quitar no sentido **mockup → app**.

---

## 7. Histórico

Um estudo anterior (2026-06-08, sobre o protótipo v2) propôs largura fluida até **1800px** e breakpoints 1440/1800. Essa proposta foi **superada** pelo mockup-contrato aprovado (24/06/2026), que adotou conteúdo travado em **1240px** e breakpoints **1500/1280/1080**. Este documento reflete o contrato vigente; os números antigos não valem mais.
