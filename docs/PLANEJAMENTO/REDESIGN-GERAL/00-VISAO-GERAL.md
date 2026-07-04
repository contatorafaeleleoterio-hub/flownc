# Visão Geral — Frente de Execução: Redesign Geral FlowNC

> **Data:** 2026-07-04 · **Revisão:** v1.1 (revisado/corrigido em 2026-07-04) · **Versão Alvo:** v4.0 · **Status:** Planejado / Pronto para Execução
> **Correções da revisão v1.1:** fonte da marca corrigida de "Inter" para **IBM Plex Sans/Mono**; meta de LCP ajustada (2,5 s / Fast 3G — Slow 3G era incoerente com 800 KB); removida ferramenta inexistente `visual_check.py` (verificação real: porteiro + pytest + QA agent + protocolo de revisão visual); diagrama Mermaid trocado por fluxo em texto simples (legível em qualquer leitor).
> **Objetivo:** Orquestrar a evolução do Design System canônico para um Manual da Marca completo, a criação em paralelo da Página de Vendas v2 (absorvendo melhorias de UX/UI), a especificação e integração de imagens profissionais e a sincronização e refino visual do Painel do aplicativo.

---

## 1. Objetivo e Estratégia da Frente

Esta frente de trabalho orquestra a evolução integrada da identidade visual e do ecossistema de produtos do FlowNC para o lançamento comercial da versão v4.0. Em vez de tratar o site, o aplicativo e os manuais como frentes isoladas, consolida-se uma **Fonte de Verdade Visual Única**: o **Manual da Marca FlowNC** (evolução de `03-DESIGN-SYSTEM.html`).

### Metas de Performance (Obrigatórias em Todas as Frentes):

| Métrica | Alvo | Observação |
| :--- | :--- | :--- |
| **Largest Contentful Paint (LCP)** | ≤ 2,5 s | Medido no DevTools com throttling "Fast 3G/4G" (Slow 3G é inviável para 800 KB — meta incoerente removida). |
| **Cumulative Layout Shift (CLS)** | ≤ 0.1 | Atributos `width`/`height` em toda `<img>`. |
| **Peso total da página (Desktop)** | ≤ 800 KB | Inclui HTML + CSS + JS + fontes + imagens above-the-fold. |
| **Peso total da página (Mobile)** | ≤ 500 KB | Imagens menores servidas via `srcset`. |
| **Peso máximo por imagem de fundo** | ≤ 150 KB | Formato WebP, qualidade 80. |
| **Peso máximo por imagem de card** | ≤ 80 KB | Formato WebP, qualidade 80. |
| **Dependências JS externas** | 0 | Nenhuma biblioteca de terceiros (ex.: jQuery, GSAP). Calculadora de ROI em Vanilla JS. |
| **Fontes web** | 2 famílias: **IBM Plex Sans + IBM Plex Mono** (canônicas da marca — nunca Inter/Roboto) | Migrar de Google Fonts para arquivos locais via `@font-face` + `font-display: swap`, subset latin, só os pesos usados (400/500/600/700 Sans · 400/600 Mono). |
| **Lazy-loading** | Obrigatório | `loading="lazy"` em toda `<img>` e `<iframe>` abaixo do fold. |

> **Regra:** Toda imagem e ativo gerado pela frente P3 ou consumido pelo P2/P4 deve cumprir estes limites. Divergências bloqueiam o Gate de aprovação da sessão correspondente.

### Objetivos Principais:
1. **Evoluir o Design System (`03-DESIGN-SYSTEM.html`) em Manual da Marca Completo:** Integrar capa institucional de apresentação da marca, navegação por menu lateral fixo (padrão `02-DS-PAGINA.html`), unificar tokens de temas (Claro/Escuro/Vendas/App), eliminar redundâncias históricas e projetar peças futuras (e-mail, social, anúncios).
2. **Construir a Página de Vendas v2 (`site/v2/`):** Desenvolver a nova versão do site (desktop e mobile) em ambiente isolado, absorvendo integralmente o plano de melhorias existente (acessibilidade, copy B2B com foco em hora-máquina parada, calculadora interativa de ROI, SVGs semânticos e remoção de barreiras no SmartScreen). A substituição em produção ocorre somente após aprovação e teste no gate final.
3. **Gerar e Integrar Ativos Visuais e Imagens:** Elaborar um brief acionável (`06-BRIEF-CRIACAO-IMAGENS.md`) com prompts prontos para geração em ferramenta externa (fotos industriais, luz fria, usinagem em operação), separando capturas reais do app de artes conceituais, mantendo honestidade absoluta (zero mockups falsos de produto). **Todas as imagens devem atender ao orçamento de peso e formato definido nas metas de performance.**
4. **Sincronizar e Refinar o Painel (`flownc/`):** Corrigir dívidas de sincronia visual entre o aplicativo Qt/WebEngine e o contrato visual (`01-PAINEL-CONTRATO-VISUAL.html`), nascidas da refatoração e auditoria do Manual da Marca. **Micro-animações devem ser leves (CSS puro, ≤ 60fps, sem bibliotecas externas).**

---

## 2. Ordem de Execução e Dependências

A execução segue uma cadência estritamente ordenada por valor, dependência arquitetural e segurança de deploy:

```
P1 · Manual da Marca (03-DESIGN-SYSTEM.html)
 ├─ define tokens e padrões ──────────► P2 · Página de Vendas v2 (site/v2/)
 └─ auditoria revela dívidas ─────────► P4 · Melhorias do Painel (flownc/ui/)

P3 · Brief & Imagens (docs/marketing/) ─ roda em PARALELO ao P1
 └─ fornece ativos WebP ──────────────► P2
```

### Cronograma e Sequência:
- **Fase 1 (Base Canônica):** **PLANO-01 (Manual da Marca)**
  - Foco na reestruturação e refatoração de `docs/_canonico/03-DESIGN-SYSTEM.html`.
  - Funde e absorve `02-DS-PAGINA.html`.
- **Fase 2 (Ativos e Mídia — em paralelo ao P1/P2):** **PLANO-03 (Imagens)**
  - Produção do `06-BRIEF-CRIACAO-IMAGENS.md` com prompts para ferramenta externa.
  - O Mestre gera as imagens; o agente otimiza (WebP @2x/@1x) e aplica em `site/v2/`.
- **Fase 3 (Construção Web — consome P1 e P3):** **PLANO-02 (Página de Vendas v2)**
  - Construção isolada em `site/v2/index.html` e `site/v2/mobile.html`.
  - Absorve as sessões M1–M8 de melhorias de conversão, a11y e copy B2B.
- **Fase 4 (Sincronia do App — deriva de P1):** **PLANO-04 (Melhorias do Painel)**
  - Execução das correções e ajustes de fidelidade visual identificados no P1.

---

## 3. Regras de Governança e Controle de Qualidade

1. **Sessões Atômicas e Critérios Mensuráveis:** Cada plano está dividido em sessões de trabalho autônomas (Ex.: S1, S2, S3). Cada sessão possui um escopo delimitado, leituras restritas (range de linhas, ≤6 arquivos por vez para economia de tokens) e um **Critério de Conclusão Mensurável (DoD)**.
2. **Protocolo de Parada ("Pode Seguir"):** O encerramento de cada sessão é marcado pela entrega do relatório de execução e verificação no terminal. O agente **obrigatoriamente aguarda a autorização explícita do Mestre ("pode seguir")** antes de iniciar a sessão seguinte.
3. **Gate de Aprovação Zero-Regressão:** Nenhuma alteração é publicada no site ao ar (`site/`) nem integrada no build do app (`flownc/dist/`) sem a aprovação formal do Mestre e sem passar nas verificações reais do projeto: `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py` (porteiro), `pytest` no venv `flownc/.venv`, QA visual via `flownc/tests/qa_agent_test.py` + `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`. *(Não existe `visual_check.py` — referência removida.)*
4. **Mockup e Contrato Primeiro:** Toda mudança visual nasce primeiro no contrato HTML (`01-PAINEL-CONTRATO-VISUAL.html` ou `03-DESIGN-SYSTEM.html`) e no arquivo canônico de copy (`01-COPY-PAGINA.md`). É terminantemente proibido editar texto ou estilo diretamente no código de produção sem aprovação prévia no contrato.

---

## 4. Registro de Superação e Arquivamento

Com a abertura desta pasta de planejamento integrado, os seguintes documentos sofrem mudança de status:

| Documento Anterior | Novo Status | Tratativa e Destino |
| :--- | :--- | :--- |
| `docs/PLANEJAMENTO/PLANO-MELHORIAS-PAGINA-VENDAS.md` | **Absorvido pelo P2** | Recebeu nota no topo informando a superação. Suas sessões (M1–M8) foram incorporadas e ordenadas por risco em `PLANO-02-PAGINA-VENDAS-V2.md`. |
| `docs/marketing/02-DS-PAGINA.html` | **A Fundir e Arquivar** | Será fundido integralmente na reestruturação do Manual da Marca (PLANO-01). Após verificação, será movido para `_arquivo/`. *(Nota: `02-DS-PAGINA.md` permanece ativo como especificação escrita de tokens).* |
| `docs/marketing/03-SPEC-IMAGENS.md` | **Base para Expansão** | Mantém-se como contrato para capturas reais de tela do app. Será complementado pelo `06-BRIEF-CRIACAO-IMAGENS.md` (PLANO-03) para imagens artísticas geradas em ferramenta externa. |

---

## 5. Índice da Pasta

- `00-VISAO-GERAL.md` (este arquivo) — Índice geral, arquitetura e regras da frente.
- `PLANO-01-MANUAL-DA-MARCA.md` — Reestruturação e refino de `03-DESIGN-SYSTEM.html` com menu lateral e seções completas.
- `PLANO-02-PAGINA-VENDAS-V2.md` — Construção isolada de `site/v2/` absorvendo melhorias de UX/UI e copy B2B.
- `PLANO-03-IMAGENS.md` — Especificação de brief e prompts (`06-BRIEF-CRIACAO-IMAGENS.md`) para geração de mídias e fundos industriais.
- `PLANO-04-MELHORIAS-PAINEL.md` — Auditoria e correção de dívidas de sincronia entre o Manual da Marca e o aplicativo Qt/WebEngine.
