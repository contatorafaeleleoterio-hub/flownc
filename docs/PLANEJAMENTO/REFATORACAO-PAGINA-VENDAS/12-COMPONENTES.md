# Etapa 12 — Planejamento dos Componentes Reutilizáveis

**Criado:** 2026-07-09 · **Etapa 12/14** · **Status:** produzido — aguarda gate "pode seguir".
**Base:** estruturas `08/09/10` (biblioteca de blocos BL1–BL9 + regras comuns) + `11-ELEMENTOS-VISUAIS.md` (inventário de ativos) + DS `docs/marketing/02-DS-PAGINA.md` (tokens/classes v2.0).
**Escopo:** inventariar os **componentes comuns às 3 versões** (A/B/C), o que cada um faz, seus tokens/classes do DS e as **variações permitidas** por versão. **Sem HTML final, sem copy definitiva, sem layout de página.**

> Princípio (herdado das etapas 8–10): A/B/C **reordenam e reênfatizam** os mesmos blocos. Logo, os componentes são **idênticos** entre versões; só mudam **conteúdo injetado** (texto/imagem-líder) e **ordem de aparição** — nunca a estrutura do componente. Divergência de estrutura entre versões = defeito.

---

## 1. Inventário de componentes compartilhados

| ID | Componente | Bloco(s) onde vive | Classe/token base (DS) | Origem |
|---|---|---|---|---|
| **C-HEADER** | Header/nav fixo + logo | topo (todas) | navbar VC `rgba(248,250,252,.85)`+blur 12px / dark; `--header-h:72px` | novo |
| **C-CTA-PRIMARY** | Botão CTA laranja | todos os blocos | `.btn-primary` (`--cta-orange`, 56px) | **[C]** DS §2 |
| **C-CTA-GHOST** | Botão secundário (abre demo) | Hero, Prova, Demo | `.btn-ghost` (48px) | **[C]** DS §2 |
| **C-CTA-STICKY** | Barra/botão CTA fixo pós-1º scroll | global | `.btn-primary` em wrapper sticky | novo |
| **C-SECTION** | Casca de seção (resumo 1 linha + container) | todos | `.container` `--max-w:1200px`, padding 80–120px | **[C]** DS §3 |
| **C-EYEBROW** | Resumo de 1 linha / kicker da seção | todos | `--f-sm`, `--tx-3-*`, uppercase leve | novo |
| **C-CARD** | Cartão genérico (dor, pilar, ROI) | BL2/BL3/BL4 | `.card` (`--radius-lg`, `--shadow-sm`, hover translateY-3px) | **[C]** DS §2 |
| **C-SHOT** | Moldura canônica de screenshot | BL1/BL3 | borda 1px `--border-dark`, `--radius-md`, `--shadow-dark` | **[C]** DS §7 |
| **C-SVG** | Ilustração/ícone SVG (sinalização) | BL2/BL4 | linha 2px, `currentColor`, `aria-hidden` | **[C]** DS §7 |
| **C-TABLE** | Tabela comparativa | BL5 | `.table-compare` (linha FlowNC destacada) | **[C]** DS §2 |
| **C-FORM** | Captura de e-mail (FORM-01) | BL7 | ver §3 | **[L] lacuna** |
| **C-ACCORDION** | Acordeão genérico (FAQ + SmartScreen/SMART-01) | BL7/BL8 | `.accordion` (chevron 180°, grid 0fr→1fr) | **[C]** DS §2 |
| **C-BADGE** | Selos SVG (Feito no Brasil, privacidade) | BL6/BL7 | SVG vetorial, sem emoji | **[C]** DS §7 |
| **C-DEMO** | Container da demo navegável | BL+ | moldura Windows; modal (A/C) / embutido (B) | **[L] lacuna** |
| **C-FOOTER** | Rodapé legal | BL9 | `--bg-dark`, links legais | novo |

**Lacunas a fichar na execução:** C-FORM (detalhado abaixo), C-DEMO. Os demais herdam ficha do DS/SPEC.

---

## 2. Comportamento comum (as 3 regras que atravessam tudo)

Da regra comum das estruturas 8–10, virando contrato de componente:

1. **C-EYEBROW obrigatório** no topo de toda seção — quem escaneia entende só pelos resumos. Um por `C-SECTION`.
2. **C-CTA-STICKY** aparece a partir do 1º scroll e **some ao entrar na Oferta (BL7)** para não competir com o C-FORM. *(Decisão desta etapa — as estruturas 8–10 definem o sticky; o comportamento de esconder no BL7 é refinamento de componente.)*
3. **CTA repetido a cada ~2 blocos**, sempre a **mesma ação e o mesmo rótulo** ("Experimentar grátis") — texto do rótulo é injetado, não variável por componente. *(Padrão SaaS B2B: "Experimentar grátis" = Slack/HubSpot/Autodesk; escassez implícita via "beta" + nota "teste gratuito por tempo limitado" em fine-print.)*

---

## 3. C-FORM — especificação do componente (lacuna nova)

Componente crítico da conversão; detalhado aqui porque nasce nesta etapa.

- **Campos:** um único input de e-mail + botão `C-CTA-PRIMARY`. Nada de nome/telefone/empresa (fricção zero — decisão do beta).
- **Estados:** `default` · `focus` (foco azul `--info`) · `enviando` (spinner, botão desabilitado) · `sucesso` (troca por mensagem + link de download real) · `erro` (borda `--err`, mensagem sob o campo). Mapear aos estados canônicos do app na execução.
- **Backend:** posta no mesmo endpoint de leads já no ar (Cloudflare Functions + D1 — ver memória de deploy). **Não reinventar captura.**
- **Privacidade:** microcopy + `C-BADGE` de privacidade ao lado; sem opt-in de spam.
- **Antipadrão:** proibido countdown falso, selo dourado, "vagas limitadas" (DS §5).
- **a11y:** `label` associado, `aria-live` para sucesso/erro, `aria-label` no botão.

---

## 4. Variações permitidas por versão (o que pode mudar)

> ⟳ **2026-07-10 — página Storytelling única.** O teste A/B/C foi congelado; a tabela abaixo fica
> de referência histórica. Na página única, a imagem-líder é uma só e a ordem é o arco D1→D7.
> Os 15 componentes seguem valendo integralmente como camada única.


Só o que as etapas 8–11 já autorizam. Tudo fora desta tabela é **igual** nas 3 versões.

| Componente | A ("conta do prejuízo") | B ("sem medo de errar") | C ("máquina rodando") |
|---|---|---|---|
| **C-SHOT (hero)** | imagem-líder = SOL-02 | HERO-01 + HERO-01b (vídeo) | HERO-01 |
| **C-DEMO** | modal | **embutido** em destaque (entre B2/B3) | modal |
| **C-CARD (ROI)** | card-líder = custo (ROI-02) cedo | padrão | card-líder = turno (ROI-03) |
| **C-TABLE** | padrão | acompanha COMP-02 (2005×2026) ao lado | padrão |
| **ordem dos blocos** | ROI sobe p/ 3º | Solução/Editor em destaque | ROI com ROI-03 |

Estrutura, tokens e classes de cada componente: **sempre os mesmos**. A variação é conteúdo/ordem, nunca marcação.

---

## 5. Handoff para implementação (etapa 13)

- Componentes viram uma **camada única** (`components.css` + parciais) consumida pelas 3 versões; A/B/C são só arquivos de **composição/ordem** + conteúdo.
- Fichar na execução: **C-FORM** e **C-DEMO** no `03-SPEC` / DS; reaproveitar o resto.
- Copy dentro de qualquer componente continua passando pelo contrato `docs/marketing/01-COPY-PAGINA.md` (propor→aprovar→aplicar).

---

## Registro
- **Concluído:** etapa 12 — inventário de 15 componentes compartilhados, comportamento comum, spec do C-FORM e matriz de variações permitidas por versão.
- **Próxima:** etapa 13 — `13-PLANO-IMPLEMENTACAO.md` (sessões de build em sandbox, roteamento A/B/C, medição, critérios de publicação).
- **Lacunas a fichar (execução):** C-FORM, C-DEMO.
- **Pendências (não bloqueiam):** Alerta nº 1 (número de tempo), valores fresa/hora-máquina.

### Changelog
- **2026-07-09 (v1.2):** rótulo do CTA revisado — "Baixar o FlowNC Beta grátis" → "Experimentar grátis" (padrão SaaS B2B; escassez via "teste gratuito por tempo limitado" em fine-print; data explícita removida de títulos).
- **2026-07-09 (v1.1):** revisão — C-SMART removido (era instância de C-ACCORDION, não componente separado; conteúdo SMART-01 absorvido pelo C-ACCORDION); atribuição corrigida da regra "sticky some no BL7" (decisão desta etapa, não herdada de 08-10); contagem corrigida para 15.
- **2026-07-09 (v1):** etapa 12 criada (planejamento dos componentes reutilizáveis).
