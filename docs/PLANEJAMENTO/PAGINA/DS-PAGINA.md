# DS-PAGINA.md — Design System da Página de Vendas FlowNC (Versão C Híbrida)

> **Versão:** 1.0 · 2026-07-03
> **Estratégia:** Versão C Híbrida — design limpo, contraste industrial (escuro no hero/fechamento, claro nas seções de leitura), foco técnico.
> **Fonte de Verdade:** Baseado nas especificações canônicas em `docs/_canonico/03-DESIGN-SYSTEM.html` e `04-DESIGN-SYSTEM.md`.

---

## 1. Bloco `:root {}` CSS Completo

Copie este bloco diretamente para o topo do seu arquivo `style.css`:

```css
:root {
  /* ── Cores da Marca (Brand) ── */
  --brand-blue: #2E6BE6;
  --brand-blue-hover: #1D58CD;
  --brand-dark: #0A0E1A;
  --brand-surface: #141C26;
  
  /* ── Ação / Conversão (Exclusivo para CTAs) ── */
  --cta-orange: #E85D04;
  --cta-orange-hover: #FF7A2F;
  --cta-orange-active: #D05103;

  /* ── Seções Claras (Light Sections — Leitura Longa) ── */
  --bg-light: #F8FAFC;
  --surface-light: #FFFFFF;
  --border-light: #E2E8F0;
  --tx-1-light: #0F172A;
  --tx-2-light: #334155;
  --tx-3-light: #64748B;

  /* ── Seções Escuras (Dark Sections — Hero, Fechamento, Cards Code) ── */
  --bg-dark: #0A0E1A;
  --surface-dark: #141C26;
  --surface-dark-2: #1E2A38;
  --border-dark: #2A384A;
  --tx-1-dark: #F8FAFC;
  --tx-2-dark: #94A3B8;
  --tx-3-dark: #64748B;

  /* ── Cores Semânticas / Estados ── */
  --ok: #10B981;
  --ok-bg: rgba(16, 185, 129, 0.1);
  --warn: #F59E0B;
  --warn-bg: rgba(245, 158, 11, 0.1);
  --err: #EF4444;
  --err-bg: rgba(239, 68, 68, 0.1);
  --info: #3B82F6;

  /* ── Tipografia (Escala Modular) ── */
  --sans: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --mono: 'IBM Plex Mono', 'Consolas', 'Fira Code', monospace;
  
  --f-h1: clamp(32px, 5vw, 52px);
  --f-h2: clamp(26px, 3.5vw, 38px);
  --f-h3: clamp(20px, 2.5vw, 26px);
  --f-body: 16px;
  --f-body-lg: 18px;
  --f-sm: 14px;
  --f-xs: 12px;

  /* ── Espaçamento (Escala 4px/8px) ── */
  --sp-4: 4px;
  --sp-8: 8px;
  --sp-12: 12px;
  --sp-16: 16px;
  --sp-24: 24px;
  --sp-32: 32px;
  --sp-48: 48px;
  --sp-64: 64px;
  --sp-80: 80px;
  --sp-120: 120px;

  /* ── Bordas e Sombras ── */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-pill: 9999px;
  
  --shadow-sm: 0 1px 3px rgba(0,0,0,0.08);
  --shadow-md: 0 4px 12px rgba(0,0,0,0.1);
  --shadow-lg: 0 12px 32px rgba(10,14,26,0.15);
  --shadow-dark: 0 12px 32px rgba(0,0,0,0.4);

  /* ── Transições e Layout ── */
  --t: 180ms cubic-bezier(0.16, 1, 0.3, 1);
  --max-w: 1200px;
  --header-h: 72px;
}
```

---

## 2. Especificação de Componentes (CSS Classes)

### Botões de Conversão
- **`.btn-primary` (CTA Laranja):** Altura 56px, padding 0 32px, fonte 18px Bold (`--sans`), cor `--tx-1-dark`, background `--cta-orange`, border-radius `--radius-md`, cursor pointer, sombra `--shadow-md`. Hover muda para `--cta-orange-hover` com translateY(-2px).
- **`.btn-ghost`:** Altura 48px, border 1px solid `--border-dark` (ou light dependendo da seção), background transparente, cor `--tx-1-dark` (ou light). Hover adiciona background sutil (`rgba(255,255,255,0.05)`).

### Cartões (Cards)
- **`.card`:** Background `--surface-light` (ou `--surface-dark`), border 1px solid `--border-light` (`--border-dark`), border-radius `--radius-lg`, padding `--sp-24`, sombra `--shadow-sm`.
- **Hover no Card:** Transição `--t`, translateY(-3px), borda acende levemente para `--brand-blue`.

### Tabela Comparativa (`.table-compare`)
- No desktop (largura > 768px): Tabela em grade estruturada com header fixo. Linha do FlowNC destacada com background sutil azul (`rgba(46,107,230,0.05)`).
- No mobile (largura ≤ 768px): Tabela se transforma em cards verticais independentes ou scroll horizontal com coluna do atributo fixa.

### Accordion de FAQ (`.accordion`)
- Borda inferior 1px solid `--border-light`.
- Cabeçalho clicável com altura mínima 56px, ícone de chevron que gira 180deg com transição `--t` quando `.is-open`.
- Conteúdo com `max-height` animado (ou `display: grid; grid-template-rows: 0fr -> 1fr`).

---

## 3. Regras de Estrutura e Layout

1. **Alternância de Seções:**
   - Hero (`#inicio`): `--bg-dark`
   - Problema (`#problema`): `--bg-light`
   - Solução (`#solucao`): `--bg-light` ou `--surface-light`
   - Economia / ROI (`#economia`): `--surface-dark` (destaque numérico)
   - Comparativo (`#comparativo`): `--bg-light`
   - Prova / Depoimentos (`#depoimentos`): `--bg-light`
   - Oferta Beta (`#baixar`): `--bg-dark` com card em `--surface-dark-2`
   - FAQ (`#faq`): `--bg-light`
   - Fechamento & Footer: `--bg-dark`

2. **Espaçamento e Containers:**
   - Todas as seções devem ter padding vertical entre `80px` e `120px` no desktop (`48px` a `64px` no mobile).
   - O container central (`.container`) tem `max-width: var(--max-w)` e `margin: 0 auto` com padding lateral de `20px`.

---

## 4. Diretrizes de Performance e Acessibilidade

- **Imagens:** Formato WebP ou AVIF, com atributos explícitos `width` e `height` para evitar CLS (Cumulative Layout Shift).
- **Tipografia:** Carregamento local das fontes IBM Plex Sans e IBM Plex Mono via `@font-face` com `font-display: swap`.
- **Acessibilidade:** Todos os botões e links de CTA com `aria-label` descritivo. Relação de contraste mínima 4.5:1 em todos os textos de leitura.
- **Redução de Movimento:**
  ```css
  @media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
  }
  ```

---

## 5. Antipadrões Proibidos (Anti-patterns)

- ❌ **Sem contadores falsos de tempo (Fake Countdown Timer).**
- ❌ **Sem selos dourados de "Garantia 100%" ou estética de infoproduto genérico.**
- ❌ **Sem fotos de banco de imagem com operários sorrindo de capacete limpo.**
- ❌ **Sem gradientes complexos no texto ou fundos com parallax pesado.**
- ❌ **Sem mais de duas famílias tipográficas.**
