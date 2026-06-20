# DESIGN SYSTEM — FlowNC

**Versão: 1.1.0** · Criado: 2026-06-19 · Atualizado: 2026-06-20
> **1.1.0 (2026-06-20):** campos "de → para" da seção recolhível deixaram de esticar (`1fr`) e passaram a usar a largura de campo padrão **190px** alinhada à esquerda. Adicionada a **§3.1 Regra de proporção** (não dimensionar no olho; sempre usar medida já padronizada).
> Documento extraído do contrato visual `mockups/design-system.html` (catálogo pronto e aprovado). Esta é a **referência escrita** do que já está definido no HTML — fonte única dos tokens, cores, tipografia, botões, componentes e regras de marca. Em caso de divergência, o **HTML é o contrato**; este doc reflete o HTML.

O catálogo tem 4 áreas: **1·App Claro**, **2·App Escuro**, **3·Vendas & Criativos**, **4·Marca & Favícon**.

---

## 1. Princípio central
- **Laranja = única cor de AÇÃO** (CTA/acento). **Azul-ardósia = estrutura** (neutros). Par complementar azul ↔ laranja.
- Tudo nasce de **tokens** (fonte única da verdade). Sem valores "no olho".
- Cada decisão vale nos **dois temas** (claro e escuro); muda a cor, não o significado.
- Texto sobre laranja é **escuro** (`--on-accent #21130A`), nunca branco (branco reprovava AA).
- Foco de teclado = **anel azul** (estado de sistema, separado da ação laranja).

---

## 2. Tokens de cor

### Marca (fixa, igual nos dois temas)
| Token | HEX | Uso |
|-------|-----|-----|
| `--brand-blue` | `#2E6BE6` | Azul da marca |
| `--brand-blue-lt` | `#5AA0FF` | Azul claro |
| `--brand-orange` | `#E85D04` | Laranja da marca |
| `--brand-orange-lt` | `#FF7A1E` | Laranja claro |
| `--brand-bg-dark` | `#0A0E1A` | Fundo escuro da marca |
| `--on-accent` | `#21130A` | Texto/ícone sobre laranja (quase-preto quente, AA) |
| `--on-sec` | `#FFFFFF` | Texto sobre secundário |

### Tema CLARO
| Papel | Token(s) |
|-------|----------|
| Fundo / superfície | `--bg #F4F6FB` · `--surface #FFFFFF` · `--surface-2 #F7F9FD` · `--rail #EAEEF6` |
| Bordas | `--border #D5DCE8` · `--border-strong #AEB9CC` |
| Texto | `--tx-1 #18212E` · `--tx-2 #4A5A70` · `--tx-3 #647289` |
| Ação (laranja) | `--accent #E85D04` · `--accent-hv #CF5204` · `--accent-ac #A8430A` · `--accent-bg #FFF1E8` · `--accent-bd #F4B48C` |
| Secundário | `--sec #2B3A4A` · `--sec-hv #1F2C39` · `--sec-tint #E7ECF3` |
| Sucesso | `--ok #1A7A3C` · `--ok-bg #E7F5EC` · `--ok-bd #9AD3AD` |
| Atenção | `--warn #97670A` · `--warn-bg #FBF1DC` · `--warn-bd #E4C273` |
| Erro | `--err #C0271E` · `--err-bg #FCEBE9` · `--err-bd #F0A49C` · `--on-err #FFFFFF` |
| Info | `--info #1D5BD6` · `--info-bg #E9F0FE` · `--info-bd #A9C6F7` |
| Código (mono) | `--code-bg #EEF1F7` |
| Scrim (overlay) | `rgba(15,21,33,.50)` |
| Foco | `--ring 0 0 0 3px rgba(46,107,230,.45)` |
| Sombras | `--shadow 0 4px 14px rgba(20,28,38,.10)` · `--shadow-2 0 16px 40px rgba(20,28,40,.16)` |

### Tema ESCURO
| Papel | Token(s) |
|-------|----------|
| Fundo / superfície | `--bg #0E1421` · `--surface #161E2C` · `--surface-2 #1E2838` · `--rail #0C1320` |
| Bordas | `--border #2A3543` · `--border-strong #3C4A5C` |
| Texto | `--tx-1 #E9EEF6` · `--tx-2 #A6B3C6` · `--tx-3 #7E8DA3` |
| Ação (laranja) | `--accent #F26511` · `--accent-hv #FF7A2E` · `--accent-ac #D2530A` · `--accent-bg #2A1E14` · `--accent-bd #5A3A1E` |
| Secundário | `--sec #2A3543` · `--sec-hv #384556` · `--sec-tint #1D2733` |
| Sucesso | `--ok #62D27D` · `--ok-bg #15251C` · `--ok-bd #2E5A38` |
| Atenção | `--warn #ECC25A` · `--warn-bg #2A2414` · `--warn-bd #5A4A1E` |
| Erro | `--err #FB7065` · `--err-bg #2A1816` · `--err-bd #5A2A26` · `--on-err #2A0E0B` |
| Info | `--info #5AA0FF` · `--info-bg #11223A` · `--info-bd #244A70` |
| Código (mono) | `--code-bg #0B111B` |
| Scrim (overlay) | `rgba(4,7,13,.64)` |
| Foco | `--ring 0 0 0 3px rgba(90,160,255,.50)` |
| Sombras | `--shadow 0 6px 20px rgba(0,0,0,.45)` · `--shadow-2 0 18px 44px rgba(0,0,0,.58)` |

### Feedback (etiquetas-pílula)
Sucesso (✓) · Atenção (⚠) · Perigo (✕) · Ação (●) — cada uma usa o trio `*-bg / *-bd / cor`.

---

## 3. Fundações

**Espaçamento (px):** `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64` (tokens `--sp-*`).

**Raio de canto:** `--radius-xs 2px` · `--radius-sm 4px` · `--radius-md 8px` · `--radius-lg 14px` · `--radius-pill 999px`.

**Elevação:** 0 = plano (só borda) · 1 = cartão flutuante (`--shadow`) · 2 = modal/menu (`--shadow-2`).

**Movimento:** `--t-fast .12s` · `--t .18s` · `--t-slow .3s`.

**Alturas de botão:** `--h-cta 56px` · `--h-btn 44px` · `--h-ghost 34px`.

---

### 3.1 Regra de proporção (obrigatória)
**Nunca dimensionar "no olho" nem por porcentagem arbitrária.** Todo elemento segue um tamanho já padronizado do DS:
- **Largura de campo padrão = 190px** (token do sistema, usado em todos os campos de formulário). Campos **não esticam** (`1fr`) — têm largura própria e ficam alinhados à esquerda. Para vários campos lado a lado, repetir o 190px com `justify-content:start`.
- **Altura de campo = 40px** · **altura de botão:** CTA 56 / normal 44 / fantasma 34.
- **Espaço** só nos degraus `4·8·12·16·24·32·48·64`; **raio** só `2·4·8·14·pill`.
- **Painel/moldura = largura cheia** (padrão de container); quem tem tamanho próprio é o **conteúdo**, não a moldura.

> Ao ajustar tamanho: achar o token/medida que **já existe** no DS e que comporta o conteúdo — não inventar valor. Diminuir deliberadamente quebra a montagem; seguir o padrão mantém tudo proporcional e reutilizável.

## 4. Tipografia
- **IBM Plex Sans** = interface · **IBM Plex Mono** = números/código.
- Escala: display `700 24px` mono · heading `700 16px` · body `400 14px/1.5` · ui (botão) `600 13px` · caption `600 12px` · label `700 10px uppercase` · mono `600 14px` (em `--code-bg`).

---

## 5. Botões
Cantos 8px (`--radius-md`), ícone + rótulo, peso único. **Uma ação principal por contexto.**

| Tipo | Classe | Aparência |
|------|--------|-----------|
| Ação principal (CTA) | `.cta` | fundo `--accent`, texto `--on-accent`, altura 56px; hover `--accent-hv`; ativo `--accent-ac` |
| Secundário | `.sec` | fundo `--sec`, texto `--on-sec`; hover `--sec-hv` |
| Fantasma (contorno) | `.ghost` | transparente, borda `--border-strong`, altura 34px; hover `--sec-tint` |
| Destrutivo | `.danger` | fundo `--err`, texto `--on-err` |
| Desabilitado | `.disabled` | fundo `--sec-tint`, texto `--tx-3`, cursor bloqueado |
| Foco (teclado) | `.focusring` | mesma base + `box-shadow: var(--ring)` (anel azul) |

---

## 6. Componentes catalogados
- **Menu (rail):** grupos com rótulo; item ativo = preenchido laranja (`--accent` + `--on-accent`); hover ilumina (`--sec-tint`); itens "em breve" com opacidade .5; rodapé com avatar + identidade.
- **Lista / linhas:** colunas em grid; cabeçalho `--tx-3` uppercase; linha com hover `--sec-tint`; seleção por **caixinha** (`.chk` → marcada `.chk.on` laranja com ✓); id em mono.
- **Indicadores (tiles):** rótulo uppercase + valor grande mono.
- **Seção recolhível (acordeão):** cabeçalho com seta `⌄`; campo "de → para" (`valor atual → novo valor`).
- **Campos de formulário (40px, mesma borda):** estados Padrão · Foco (borda `--sec` + anel) · Erro (borda `--err` + nota) · Sucesso (borda `--ok` + nota) · Desabilitado · Com unidade. Estado se lê pela **borda + nota**, nunca por fundo gritante.
- **Controles:** toggle (ligado = laranja) · segmentado (4 abas: Substituir/Inserir/Renomear/Remover, ativa = laranja) · seletor (`select` com chevron).
- **Etiquetas/progresso/avisos:** badges (neutro/ok/warn/err) · barra de progresso (preenche em `--accent`) · toast (borda-esquerda colorida + ícone).

---

## 7. O que NÃO usar (no app)
- ✕ Roxo / múltiplas cores de ação — só laranja age.
- ✕ Gradientes aleatórios e glow — sem cara de IA.
- ✕ Sombras pesadas / neon — acabamento sóbrio.
- ✕ Emojis e glifos decorativos — só ícones funcionais.
- ✕ Raios de canto inconsistentes — sempre a mesma escala.
- ✕ Brilho 3D de marketing dentro do app — isso é só para criativos.

---

## 8. Vendas & Criativos (tom expressivo)
Oposto da sobriedade do app: títulos grandes (display até 64–76px), contraste forte, **glow e profundidade permitidos**, fundos escuros cinematográficos, mockups com 3D. Mesma marca, energia maior. CTA de campanha = laranja com sombra forte.
**Mesmo aqui, evitar:** roxo/cores fora da marca, mais de uma cor de ação, stock "cara de IA", excesso de efeitos competindo.

---

## 9. Marca & Favícon
- **Wordmark:** `Flow` azul (`--brand-blue-lt` no escuro / `#2E6BE6` no claro) + `NC` laranja (`--brand-orange`), **itálico** (= movimento/fluxo), com a **marca de linhas de velocidade** (3 barras decrescentes em gradiente azul).
- **Versões:** fundo escuro (preferencial) · fundo claro · mono 1 cor (branco).
- **Área de proteção:** respiro mínimo ao redor = altura da letra. **Tamanho mínimo** ≈ 110px de largura (digital).
- **Cores da marca:** `#2E6BE6` · `#5AA0FF` · `#E85D04` · `#FF7A1E` · `#0A0E1A`.
- **Favícon:** em tamanhos pequenos a wordmark some → usa só a **marca de linhas** azul sobre fundo escuro, alinhada à esquerda. Tamanhos: 64 · 48 · 32 · 16.

---

## 10. Dívida de sincronia
A paleta do app (`flownc/ui/theme.py` + `style.qss`) ainda usa a cor antiga (`#EC5A12` etc.). Portar para esta paleta **só depois** do DS fechado (regra MOCKUP PRIMEIRO). Backup do catálogo pré-refino: `Desktop\FlowNC_design-system_ORIGINAL_2026-06-19.html`.
