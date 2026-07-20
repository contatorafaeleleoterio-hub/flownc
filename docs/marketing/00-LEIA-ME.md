# docs/marketing/ — Documentos CANÔNICOS de vendas e marketing do FlowNC

> **Toda execução relacionada à página de vendas, marketing ou atualização da página passa por esta pasta.** Assim como `docs/_canonico/` é a verdade do PRODUTO, esta pasta é a verdade do MARKETING. Não editar texto/visual do site sem passar pelos contratos daqui.

## Papéis (numerados por importância)

| Doc | Papel | Regra |
|---|---|---|
| **`01-COPY-PAGINA.md`** ★ | **CONTRATO da copy** — todo texto que está NO AR em `docs/site/index.html` (`docs/site/mobile.html` é só redirect, sem texto próprio) | Mudança de texto: propor no doc → Mestre aprova → aplicar no HTML. Proibido editar HTML direto. |
| **`02-DS-PAGINA.md`** + **`02-DS-PAGINA.html`** | **CONTRATO visual da página** — o `.md` é a fonte dos tokens; o `.html` é a versão navegável (menu lateral, capa de marca, tema claro VC, componentes demonstrados ao vivo, diretrizes de imagem) | Mudança visual do site nasce aqui (par espelhado, como `03-DESIGN-SYSTEM.html`+`04-DESIGN-SYSTEM.md` no app). Divergência .md ↔ .html = dívida. |
| **`03-SPEC-IMAGENS.md`** | **CONTRATO das imagens** — ficha de produção de cada captura/SVG da página | Imagem nova ou refeita = ficha atualizada aqui primeiro. |
| `04-PESQUISA-PAGINA-VENDAS.md` | **Estratégia-mãe** (referência) — mercado, concorrentes, ângulos, princípios de CRO, testes A/B | Consulta; não muda sem nova pesquisa. Fundamenta os contratos. |
| `05-BANCO-DE-COPY v2.md` | **Repositório de textos** — headlines, dores, ganchos, CTAs, objeções DISPONÍVEIS (usados e não usados) | Celeiro de opções para refino e anúncios. Nada daqui está "no ar" só por estar aqui. |

## O que NÃO mora aqui

- **Planos de execução** (coisas a fazer): `docs/PLANEJAMENTO/PLANO-EXECUCAO-PAGINA-VENDAS.md`, `PLANO-BETA-TESTADORES.md`, `PLANO-PAINEL-ADMIN.md`, `PLANO-CAPTURA-EMAIL.md`.
- **O site em si:** `docs/site/` (HTML/CSS/JS e imagens).
- Contratos do produto/app: `docs/_canonico/`.

## Fluxo padrão de uma alteração na página

1. Texto → propor em `01-COPY-PAGINA.md` (marca `🔶 PROPOSTA`) · Visual → `02-DS-PAGINA.md` · Imagem → `03-SPEC-IMAGENS.md`.
2. Mestre revisa e aprova.
3. Aplicar em `docs/site/index.html` (página única responsiva — `mobile.html` é só redirect), remover a marca, registrar no changelog do doc.

**Criar página nova ou reformar estruturalmente** (blueprint seção a seção, não texto pontual): `docs/operacional/protocolo_pagina_vendas_flownc/PROTOCOLO.md`.

**Criar/refazer copy do zero** (gerar variações novas a partir de briefing): seguir `central_rafael/protocolos/PROTOCOLO-COPY-POR-BRIEFING-v1.0.md` (pasta central do Mestre, fora deste repo) — briefing-fonte-única → variações ranqueadas com autocrítica → aprovação (⭐) → só então entra no contrato `01-COPY-PAGINA.md`.

## Roteiro de vídeo / animação / demo

Gatilho **"criar roteiro de vídeo"** (ou animação/demo/tutorial) → `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md`. Começa com a **Fase 0 de perguntas** (uso, objetivo, cenário, estados, formato) antes de escrever; roteiro tem que ser **espelho do fluxo real** (contrato `01-PAINEL-CONTRATO-VISUAL.html` vence). Roteiros ficam em `docs/marketing/recurso_visuais/roteiro_videos/` (briefing em `00-BRIEFING-VIDEO.md`, roteiro de cliques em `01-ROTEIRO-DEMO.md`).

## Organização das pastas e docs por seção

Gatilho **"organizar o site"** → `docs/operacional/PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` (idempotente: cria a estrutura se faltar, verifica/corrige se já existir). Ele separa **produção** (raiz de `site/`, intocável direto), **em refino** (`site/_refino/`) e **versões** (`site/_versoes/`), e mantém os espelhos de copy **por seção** com o **racional** de cada texto/imagem em `site-no-ar/` e `site-em-refino/`.
