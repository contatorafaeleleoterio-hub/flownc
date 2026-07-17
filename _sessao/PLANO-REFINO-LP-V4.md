# Refino LP v4 — Auditoria da execução do Gemini + plano de design profissional

## Contexto

O Gemini executou o Estágio 3 (HTML) da LP v4 em `docs/site/_refino/lp-v4/` (index.html + lp-v4.css + lp-v4.js). A página **funciona e é ~95% fiel à copy congelada (Parte E)**, mas o resultado visual é amador: a fonte da marca (IBM Plex) nunca é carregada, tokens divergem do DS, o miolo é genérico (cartões brancos vazios, ícones toscos, espaço morto) e há bugs de mobile. O Mestre pediu: análise, verificação do que foi implementado, mapeamento, refinamento e relatório completo para elevar o site ao padrão de página de vendas de alto valor.

**Escopo protegido (não reabrir):** copy Parte E congelada · 10 seções na ordem aprovada · categoria "Editor CNC" · sem prints do painel no miolo · máx. 2 fotos de fundo · sem libs externas · orçamento 1,5 MB / Lighthouse ≥90 · placeholders VIDEO-01 e SMART-02 permanecem até os ativos existirem.

---

## Índice de etapas (regra global de acompanhamento)

1. Relatório interativo completo — materializar a auditoria em `_sessao/` + atualizar `entrega.html` — **Modelo intermediário**
2. Fundação técnica — fontes IBM Plex locais + `:root` canônico do DS + correções de copy/acentos + bugs — **Modelo intermediário**
3. Refino tipográfico e de ritmo — escala do DS, medidas de leitura, DNA técnico (mono), fechos como momentos — **Modelo avançado**
4. Refino de componentes — ícones redesenhados, cartões com mini-visuais, SmartScreen fiel, accordion, form, footer — **Modelo avançado**
5. QA completo + recapturas antes/depois + orçamento de peso — **Modelo intermediário**
6. GATE do Mestre — revisão no navegador + aprovação das animações por número + próximos passos — **Mestre**

Cada etapa termina com reporte curto e espera do "pode seguir".

---

## AUDITORIA (conteúdo do relatório da Etapa 1)

### A. Verificação do plano de execução (12 etapas do `_sessao/PLANO-EXECUCAO-LP-V4.md`)

| Etapa | Status | Observação |
|---|---|---|
| 0 Área de refino | ✅ | criada; falta só `assets/media/` |
| 1 HTML 10 seções | ✅ | ordem e âncoras corretas, `data-versao` ok |
| 2 CSS visual | ⚠️ parcial | tema escuro/claro ok, mas tokens divergem do DS (ver C) |
| 3 Componentes | ⚠️ parcial | todos existem; qualidade baixa (ver D) |
| 4 Formulário | ✅ | payload/honeypot/mensagens corretos; `lead.js` adiado certo p/ promoção |
| 5 Ativos | ⏳ pendente | VIDEO-01 e SMART-02 são pendências conhecidas; placeholders declarados (ok em refino) |
| 6 Animações | ⚠️ violação leve | implementou a nº 10 (header encolhe) sem aprovação por número |
| 7 Performance | ❌ falha grave | **fontes IBM Plex não carregadas** (nenhum @font-face); resto ok (preload, defer, lazy) |
| 8 QA | ❌ falhou | bug mobile de CTA, acentos errados, copy divergente no SmartScreen |
| 9–12 Promoção/deploy | ➖ n/a | corretamente não executadas (dependem de aprovação) |

### B. Defeitos de copy (vs Parte E — corrigir, copy é contrato)

1. `index.html:95` — "Voce conhece essa rotina:" → **"Você conhece"** (acento).
2. `index.html:147` — "Voce ve o que muda…" → **"Você vê"**.
3. `index.html:28` — header CTA "Baixar gratis" → **"Baixar grátis"**.
4. SmartScreen (E.7): texto reescrito — restaurar literal: "Clique em **Mais informações → Executar assim mesmo** e o FlowNC abre normalmente."; legenda do print ausente: "É esta tela azul. Ela aparece só na primeira vez que você abre cada versão."; o ⚠ do contrato entra como **SVG** (anti-padrão do DS proíbe emoji estrutural).
5. Figcaption do hero **inventada** ("Monte uma troca, confira a fila…") — remover; no mobile o DS §8 manda o **subtítulo virar a legenda do vídeo** (reordenar em vez de duplicar).
6. Aria-labels sem acento ("Navegacao", "Previa", "Animacao") — corrigir.

### C. Divergências do DS (02-DS-PAGINA.md §1–§4, §8)

1. Tokens errados: `--tx-2-dark` deve ser `#94A3B8` (está `#CBD5E1`), `--tx-3-dark` deve ser `#64748B`; `--max-w` 1200px (está 1180); faltam `--f-*`, `--sp-*`, `--cta-orange-active`, `--ok-bg/--err-bg/--info`, `--shadow-lg`, `--img-overlay*`, `--img-filter`, `--vc-*`. Colar o bloco `:root` canônico completo.
2. `.btn-primary` do DS: altura 56px, padding 0 32px, fonte 18px bold (está 52/24/16).
3. Accordion do DS: **chevron SVG girando 180°** (está "+/−" em texto).
4. Hover de card do DS ausente: translateY(-3px) + borda `--brand-blue`.
5. Rodapé: DS §8 manda **logo em cinza** (está colorida) — `filter: grayscale(1)` + opacidade.
6. Pesos tipográficos 800/900 usados no CSS **não existem na IBM Plex** (máx. 700) — normalizar para 600/700 ao ativar a fonte.
7. Escala tipográfica própria em vez de `--f-h1/h2/h3` do DS.

### D. Bugs funcionais

1. **Mobile ≤390px:** `.btn { white-space: nowrap }` + label "Me manda o link pra baixar no PC" + `width:100%` → texto estoura o botão (visível na captura 390px). Permitir quebra ou reduzir fonte no mobile.
2. `image-set()` sem fallback `url()` e sem `-webkit-image-set` → navegador antigo fica sem foto de fundo no hero/fechamento.
3. `setInterval` do G54→G55 roda para sempre mesmo fora da tela — pausar via IntersectionObserver.
4. Header mobile fica **só com a logo** (nav e CTA somem) e o botão fixo só aparece depois do hero — dobra mobile sem CTA de header. Propor: manter CTA compacto no header mobile (decisão visual, mostrar no gate).
5. Capturas full-page enganam: `.reveal` (opacity 0) faz seções parecerem em branco — corrigir o script de captura para forçar `.is-visible` (artefato, não bug do site — mas o script de QA precisa disso).

### E. Diagnóstico de design — por que parece amador (base do refino)

1. **Fonte de sistema** — sem IBM Plex, a marca não existe na página (nem na produção atual, diga-se).
2. **Miolo sem DNA industrial** — poderia ser qualquer SaaS: nada de mono técnico, numeração, precisão. A receita aprovada é "tipografia protagonista + ícones SVG + 1 micro-animação".
3. **Cartões genéricos com espaço morto** — step-cards de 270px quase vazios (passos 1 e 3), listas de features como tirinhas finas.
4. **Ícones SVG toscos** — desenhados à mão fora de grid; DS §7.3 pede linha 2px, grid 24px, cantos arredondados.
5. **Fechos de seção tratados como parágrafo comum** — "Não é falta de atenção. É ferramenta errada pro trabalho." é o soco da página e está pequeno.
6. **Sem microdetalhe premium** — sem hovers de card, transições pobres, placeholder do SmartScreen é um retângulo azul chapado, footer desequilibrado (grid 4 colunas com conteúdo solto).
7. **Hierarquia frouxa** — sem medida de leitura (linhas longas), espaçamentos uniformes sem ritmo (§3 do DS pede 80–120px desktop / 48–64 mobile com intenção).

---

## PLANO DE REFINO (execução após aprovação)

### Etapa 1 — Relatório interativo completo
- Criar `_sessao/relatorio-refino-lp-v4.html` (padrão visual dos relatórios da mesa, tokens dark do DS): tudo da auditoria acima + capturas atuais + tabela de conformidade + a receita do refino + pendências (VIDEO-01, SMART-02, animações por número, promoção).
- Atualizar o JSON de `_sessao/entrega.html` com os arquivos da entrega.
- Entregar caminho absoluto em bloco de código.

### Etapa 2 — Fundação técnica (arquivos: `_refino/lp-v4/*`, novo `docs/site/assets/fonts/`)
- **Fontes:** baixar IBM Plex Sans (400/600/700) + IBM Plex Mono (500) WOFF2 subset latin (repo oficial IBM/plex, licença OFL) → `docs/site/assets/fonts/` (fora do `_refino`, para a produção herdar). `@font-face` com `font-display: swap`; `<link rel="preload" as="font">` só no peso do H1 (700). ~120–160 KB no orçamento.
- Substituir o `:root` pelo bloco canônico completo do DS §1; remapear usos (`--tx-2-dark` etc.); normalizar pesos 800/900 → 600/700.
- Corrigir os 6 defeitos de copy (B) e os bugs 1–3 (D): quebra de linha no CTA mobile, fallback de `background-image`, pausa do interval.
- Logo cinza no rodapé; criar `assets/media/` vazia com `.gitkeep`.

### Etapa 3 — Refino tipográfico e de ritmo (CSS, sem tocar copy)
- Aplicar escala `--f-h1/h2/h3` do DS + tracking negativo em títulos grandes; medida de leitura (~60–70ch corpo, ~34ch fechos).
- **DNA técnico:** eyebrows/labels de seção em IBM Plex Mono (ex.: `01 / PROBLEMA`), numeração mono nos passos, `hero` support-line como sequência técnica separada por `·` já existente porém com mono + espaçamento.
- Fechos de seção ("Não é falta de atenção…", "Vira uma tarefa só.", "E tem mais…") como momentos tipográficos grandes (f-h3+, cor `--tx-1`, largura curta).
- Ritmo de espaçamento com `--sp-80/--sp-120` (desktop) e `--sp-48/--sp-64` (mobile), variando por seção em vez de 88px uniforme.
- Hero: moldura canônica do vídeo (§7.1: borda 1px `--border-dark`, raio `--radius-md`, sombra `--shadow-dark`), overlay via `--img-overlay-lateral`, filtro `--img-filter`.

### Etapa 4 — Refino de componentes (HTML+CSS+JS)
- **Ícones:** redesenhar os 8 SVGs no padrão §7.3 (grid 24px, stroke 2, cantos arredondados, `currentColor`, `aria-hidden focusable="false"`), papel azul (dor/estrutura).
- **Seção 3 (problema):** blocos tipográficos com número/ícone alinhados e fecho destacado (receita: "3 blocos tipográficos", não cards soltos).
- **Seção 4 (passos):** preencher o espaço morto sem print — passo 1 ganha mini-lista mono de arquivos (`O2500.cnc…`, tipografia pura), passo 3 ganha mini-diff tipográfico (linha antiga esmaecida → linha nova com check verde). A G54→G55 do passo 2 ganha o comportamento aprovado da ficha nº 5 (flash âmbar → troca → verde, pausa de ~3s ao completar).
- **Seção 5 (features):** manter lista (contrato), com craft: divisores, ícone alinhado, título mono opcional, hover do DS.
- **Seção 6 (SmartScreen):** placeholder vira mock HTML/CSS **fiel à tela azul real do Windows** (título "O Windows protegeu o computador", link "Mais informações", botão "Executar assim mesmo" destacados) — identificado como placeholder no código até o SMART-02 existir; legenda do contrato embaixo.
- **FAQ:** chevron SVG girando (DS §2), divisores, largura de leitura.
- **Form (Seção 9):** microinterações completas da ficha nº 11 (já prevista no plano): anel de foco, spinner → check verde, shake curto no erro.
- **Footer:** grid equilibrado (marca+tagline / contato / legal), logo cinza, `--f-sm`.
- **Sticky CTA + header:** manter; propor no gate o CTA compacto no header mobile.

### Etapa 5 — QA + evidência
- Rodar o QA da Etapa 8 do plano original: âncoras, accordion via teclado, form (válido/inválido/honeypot — servir `docs/site/` com `python -m http.server` e abrir `/_refino/lp-v4/`), 360/390/768/1366/1920.
- `rg -n "editor em lote|editor de G-code em lote|Editor CNC em lote|gravar|backup" docs/site/_refino/lp-v4/` → zero em copy visível.
- Script de captura (Playwright, reaproveitando o padrão de `_sessao/capturar_lp_v4.py`) com `.reveal` forçado visível → capturas antes/depois nas 2 larguras para o relatório.
- Somar peso da carga inicial (HTML+CSS+JS+fontes+poster) ≤ 1,5 MB.

### Etapa 6 — GATE do Mestre
- Mestre abre no navegador e valida o refino.
- Decidir por número as animações ainda 🔶: **1** (cascata no topo), **2** (sublinhado "de uma vez"), **4** (dores em sequência), **7** (números que se desenham), **8** (pulso no botão), **10** (header encolhe — já implementada, ratificar ou remover), **12** (respiração do fundo). Recomendação: aprovar 1, 2, 4 e ratificar 10; deixar 7, 8, 12 de fora (sobriedade).
- Registrar próximos passos fora deste refino: produzir VIDEO-01 + SMART-02 → trocar placeholders → Etapas 9–11 (promoção a `docs/site/index.html` + `lead.js` E.12 + deploy) só com ordem do Mestre.

---

## Arquivos a modificar/criar

- `docs/site/_refino/lp-v4/index.html`, `assets/css/lp-v4.css`, `assets/js/lp-v4.js` (refino em cima do existente)
- **Novo:** `docs/site/assets/fonts/` (4 WOFF2 IBM Plex + licença OFL)
- **Novo:** `_sessao/relatorio-refino-lp-v4.html` · atualizar `_sessao/entrega.html` (só o JSON)
- **Novo:** `_sessao/capturar_refino_qa.py` (capturas de QA)
- Sem tocar: contratos `docs/marketing/*`, produção `docs/site/index.html`, `functions/`, `flownc/` (não bumpa versão — é doc/marketing).

## Verificação

1. Navegador: `docs/site/_refino/lp-v4/index.html` renderiza as 10 seções com IBM Plex, sem overflow em 360–1920.
2. `python -m http.server` em `docs/site/` → form responde com mensagem de erro do contrato (endpoint 404 local, prova o caminho de erro); honeypot silencioso.
3. Capturas Playwright antes/depois anexadas ao relatório; `rg` de termos proibidos limpo; peso inicial somado ≤ 1,5 MB.
4. Commit no branch `preview-melhorias` ao encerrar (sem push), conforme regra global.
