# Painel Administrativo — FlowNC (página de vendas + beta)

> Criado: 2026-07-03 · Status: **APROVADO pelo Mestre (2026-07-03)** — pesquisa de alternativas prontas feita (Directus/NocoDB = servidor pago/complexo; d1-manager/FlareBase = cara de ferramenta técnica); decisão: painel próprio deste plano.
> Ordem aprovada: v1 backend gravando ✅ CONCLUÍDA (2026-07-04 — `PLANO-CAPTURA-EMAIL.md`, página no ar em https://flownc-site.pages.dev com leads no D1) → **próximo passo = v2** (casca + Visão geral + Leads + Exportar CSV + Cloudflare Access).
> Base fornecida pelo Mestre: `flownc_dev_dashboard.html` (painel de gestão de desenvolvimento já feito). Este documento **extrai a lógica e a dinâmica** dessa base, refina e define o painel administrativo da operação de vendas/beta.
> Relação: consome os dados que a página de vendas grava (leads, downloads, visitas por versão — ver `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` Anexo D) e o calendário do beta (`PLANO-BETA-TESTADORES.md`).

## 1. O que foi extraído da base do Mestre (e será mantido)

O dashboard fornecido tem uma arquitetura simples e eficaz que será reaproveitada como **casca** do painel administrativo:

**Estrutura visual (manter igual):**
- Layout em grade `sidebar (200px) + main`: menu lateral com seções, topbar com título + badge de status + data.
- **Tokens idênticos ao DS do FlowNC** (azul `#2E6BE6` marca, laranja `#F26511` ação/destaque, dark `#0A0E1A`, IBM Plex) — o painel já "é FlowNC" sem retrabalho.
- Componentes prontos: `panel` (cartão com cabeçalho), `stat-card` (número grande + rótulo + delta), `badge` semântico (ok/warn/err/info/accent), `progress-bar` com gradiente azul→laranja, `tab-row` com abas-filtro, linhas de lista com hover, timeline com pontos coloridos (`ver-row`/`ver-dot`), modal de cadastro.

**Dinâmicas (manter o padrão):**
- Navegação por seções: `showSection(id)` esconde/mostra blocos e re-renderiza a seção ativa — SPA sem framework, leve.
- Estado central único (`state`) + persistência automática (`save()`/`load()`); na base é `localStorage` — no painel admin, o mesmo desenho aponta para a API (ver §3).
- Render por template string por seção (`renderPlans/renderLinks/...`) — funções pequenas, uma por lista.
- Abas como filtros do mesmo dado (Todos/Pendentes/Implementados) — reaproveitar para filtros de período e de versão A/B/C.
- CRUD leve com modal (links rápidos) + **arrastar para reordenar** (dragstart/dragover/drop) — manter para os links.
- Toggle de status com um clique na linha (plano pendente↔implementado) — padrão bom para marcar lead como "contatado".

**Refinos na casca (melhorias sobre a base):**
- `showSection`/`switchTab` dependem do `event` global implícito — trocar por parâmetro explícito (bug latente em navegadores estritos).
- Ícone com dois atributos `class` duplicados no item de objetivo (linha do grip) — corrigir.
- Dados hoje "chumbados" no HTML (gates, sessões, progresso) — no painel admin TUDO vem do estado/API; zero número decorativo.
- Acessibilidade: `nav-item` vira `<button>` com `aria-current`; abas com `role="tab"`.
- Responsivo: sidebar colapsa em ícones abaixo de 900px (o Mestre vai abrir no celular).

## 2. O que muda: de "dev dashboard" para "painel da operação"

A base gerencia o DESENVOLVIMENTO (gates, planos, sessões). O painel administrativo gerencia a OPERAÇÃO da página/beta. Seções novas (na casca mantida):

| Seção (sidebar) | Conteúdo | Componente da base reaproveitado |
|---|---|---|
| **Visão geral** | 4 stat-cards: Visitas · Leads (e-mails) · Downloads · Taxa de conversão (download/visita). Cada um com delta vs período anterior. Abaixo: gráfico de barras por dia (14 dias) e contagem regressiva do beta ("expira em X dias — 01/09/2026") | `stat-card`, `progress-bar`, `badge` |
| **Leads** | Tabela: e-mail · nome · versão de origem (A/B/C) · data · status (novo/contatado — toggle no clique). Filtros por aba (Todos/A/B/C) + busca. Botão **Exportar CSV** | `plan-list`, `tab-row`, toggle de status |
| **Downloads** | Lista de eventos de download (data, versão de origem, build baixado) + total por build | `ver-row` timeline |
| **Versões A/B/C** | Comparativo lado a lado: visitas, leads, downloads e conversão POR VERSÃO — a decisão do teste A/B em uma tela. Destaque laranja na vencedora | `grid3` + `stat-card` |
| **Beta** | Build atual (nome do ZIP, data, expiração 01/09/2026), dias restantes, checklist de rodada (espelho leve do `PLANO-BETA-TESTADORES.md`) | `gate-grid` adaptado |
| **Links rápidos** | Igual à base (CRUD + drag): página A/B/C, pasta de builds, Gmail, Cloudflare | `link-pill` + modal |

Fora de escopo do painel v1: responder e-mails, editar a página, gerenciar pagamentos (não existem no beta).

## 3. Arquitetura de dados (mesmo desenho da base, backend real)

A sacada da base — **um `state` único + `save()/load()`** — é mantida; muda só a origem:

```
Página de vendas (A/B/C)                    Painel administrativo (/admin)
  └─ Pages Function POST /api/lead            └─ Pages Function GET /api/stats
  └─ Pages Function POST /api/evento               (lê o D1, devolve o `state` pronto)
        │                                              │
        ▼                                              ▼
   Cloudflare D1 (SQLite gerenciado, plano gratuito)
   ├─ leads(id, email, nome, versao, origem, criado_em, status)
   ├─ eventos(id, tipo: visita|demo|download, versao, origem, build, criado_em)
   └─ builds(id, arquivo_zip, data_build, expira_em)

   Ajuste 2026-07-03: no beta a página é UMA só (decisão "C híbrida") — `versao`
   grava 'C' fixo e o campo novo `origem` ('desktop'|'mobile') diferencia as duas
   páginas reais (`index.html`/`mobile.html`). Os filtros A/B/C do painel viram
   filtros por `origem` até existir teste A/B de verdade. O ZIP fica no GitHub
   Releases (não em R2).
```

- **Tudo no plano gratuito do Cloudflare** (Pages + Functions + D1) — decisão do Mestre de custo zero mantida.
- O painel é um HTML estático (a casca da base) que faz `fetch('/api/stats')` no lugar do `localStorage.getItem` — a função `load()` vira assíncrona e o resto do padrão de render fica igual.
- Links rápidos e anotações pessoais podem continuar em `localStorage` (só o Mestre usa).
- **Proteção de acesso:** `/admin` protegido por **Cloudflare Access** (gratuito, login pelo próprio Gmail do Mestre) — sem senha própria para manter, sem código de autenticação para errar.
- Exportar CSV: gerado no navegador a partir do `state` (sem backend extra).

## 4. Regras de dados (para a página gravar certo desde o dia 1)

1. Toda visita registra `evento(tipo=visita, versao)` — via beacon leve, sem cookie (LGPD-friendly, complementa o Cloudflare Web Analytics).
2. Todo envio de formulário grava `lead(email, nome?, versao)` — e-mail normalizado (minúsculo, trim), duplicado não conta duas vezes (upsert).
3. Todo clique confirmado de download grava `evento(tipo=download, versao, build)`.
4. Abertura da demo grava `evento(tipo=demo, versao)` — mede o interesse intermediário.
5. `versao` vem da URL da página (A/B/C) e acompanha o lead para sempre — é o que permite o comparativo do teste.

## 5. Roadmap de construção (pós-página)

- **v1 (junto com a publicação da página):** apenas o BACKEND gravando (leads/eventos no D1). Sem interface — os dados já nascem certos. Conferência via export manual.
- **v2 (primeira semana no ar):** casca do painel + Visão geral + Leads + Exportar CSV + Cloudflare Access.
- **v3:** Versões A/B/C comparativo + Downloads + seção Beta com contagem regressiva.
- **v4 (se valer a pena):** o painel de DESENVOLVIMENTO do Mestre (base original) entra como aba/rota irmã — um painel só para tudo.

## 6. Decisões registradas

- Expiração do beta calculada: **hoje (03/07/2026) + 60 dias = 01/09/2026** (se o build sair em outra data, recalcular = data do build + 60).
- CNPJ: **fora do escopo por enquanto** (rodapé da página sai só com e-mail de contato).
- Gmail: em criação pelo Mestre (entra aqui, na página e no app quando existir).
