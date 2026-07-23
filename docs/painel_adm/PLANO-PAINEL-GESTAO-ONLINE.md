# Plano — Painel de Gestão FlowNC (versão online, Cloudflare)

> Documento de execução para o Claude Code. Escopo: infraestrutura do painel pessoal de
> acompanhamento do projeto FlowNC (fora do produto FlowNC em si — ferramenta do Mestre).

---

## 1. Objetivo

Publicar o Painel de Gestão como site estático + API no Cloudflare, com:
- Leitura/escrita de estado em Cloudflare KV via Worker.
- Autenticação simples por senha (uso individual, sem sistema de usuários).
- Edição inline pelo painel (botões, inputs, "+ adicionar").
- Leitura do estado pelo Claude Code no início de sessão (`GET /api/estado`), e
  escrita pontual ao final de sessão (`POST /api/estado`) para os campos que o
  Mestre autorizar (gates, histórico de sessões, itens).
- Um bloco de métricas ("analytics": progresso %, contagem de dívidas, etc.)
  **calculado no Worker a partir dos dados brutos** — nunca escrito manualmente,
  nunca dependente de interpretação do Claude.

## 2. Arquitetura

```
Navegador (painel HTML/CSS/JS)
        │  fetch()
        ▼
Cloudflare Worker  ──────►  Cloudflare KV  (chave única: "flownc:painel")
        ▲
        │  fetch() / curl no início e fim de sessão
Claude Code (bash_tool)
```

- **Cloudflare Pages**: hospeda o painel estático (HTML/CSS/JS puro, sem build step
  necessário — pode publicar o mesmo arquivo único já em uso).
- **Cloudflare Worker**: uma função com rotas:
  - `POST /api/login` — recebe senha, valida contra secret, devolve cookie de sessão
    (ex: JWT simples assinado ou token opaco com expiração, guardado em KV separado
    `flownc:sessions` ou como cookie HttpOnly assinado — decisão do Claude Code,
    manter simples).
  - `GET /api/estado` — devolve o JSON completo do KV + bloco `analytics` calculado
    on-the-fly (não persistido). Requer sessão válida.
  - `POST /api/estado` — recebe um patch parcial (merge raso por seção: `gates`,
    `itens`, `roadmap`, `pendencias`, `dividas_sincronia`, `historico_sessoes`),
    grava no KV, atualiza `atualizado_em`/`atualizado_por`. Requer sessão válida.
- **Cloudflare KV**: namespace `FLOWNC_PAINEL`, chave `flownc:painel` guardando o
  JSON completo (ver `schema-estado.json` anexo — é o contrato de campos).

## 3. Cálculo de analytics (no Worker, não no cliente nem via LLM)

Ao responder `GET /api/estado`, o Worker calcula e anexa um bloco `analytics`:
- `progresso_pct`: gates com status `done` / total de gates.
- `gate_atual`: id do primeiro gate com status `active` (fallback: último `done` + 1).
- `dividas_sincronia_count`: `dividas_sincronia.length`.
- `itens_por_status`: contagem de `itens[].status` agrupada (`concluido`,
  `em_andamento`, `pendente`, `bloqueado`).
- `pendencias_count`: `pendencias.length`.

Esse bloco nunca é salvo no KV — é sempre recomputado na leitura, para nunca
dessincronizar dos dados brutos.

## 4. Autenticação

- Senha única definida como Cloudflare Worker Secret (`wrangler secret put PAINEL_SENHA`).
- Sessão simples: token opaco (ex: `crypto.randomUUID()`) salvo em KV
  (`flownc:sessions`, TTL de alguns dias) e devolvido como cookie `HttpOnly; Secure;
  SameSite=Strict`.
- Todas as rotas `/api/*` exceto `/api/login` exigem o cookie válido.
- O Claude Code, ao chamar a API via `curl`, usa uma credencial separada (outro
  secret, ex: `PAINEL_TOKEN_AGENTE`) — não a senha do Mestre — para não misturar
  sessão humana com sessão de agente. Rota de login de agente pode ser mais simples:
  header `Authorization: Bearer <PAINEL_TOKEN_AGENTE>` direto, sem cookie.

## 5. Contrato de escrita para o Claude Code

O Claude Code só deve escrever, ao final de uma sessão, nestes campos (conforme
combinado com o Mestre):
- `gates` (atualizar status quando uma fase mudar).
- `itens` (atualizar status/nota de um `ITEM-0N` quando o trabalho avançar).
- `historico_sessoes` (append de uma nova entrada — nunca editar entradas passadas).
- `dividas_sincronia` (adicionar/remover quando identificar ou resolver uma).

Campos que o Claude Code **não** deve escrever sem pedido explícito do Mestre:
`roadmap`, `pendencias` — esses refletem prioridades e decisões de produto/negócio,
não estado técnico.

Sugestão de rotina a registrar no `CLAUDE.md`/`HANDOFF.md` do projeto FlowNC:
> Ao final de cada sessão de trabalho, se algum gate, ITEM ou dívida de sincronia
> mudou de status, atualizar via `POST /api/estado` (ver `PROTOCOLO-PAINEL-GESTAO.md`)
> e registrar uma entrada em `historico_sessoes` com resumo objetivo do que foi feito.

## 6. Passos de execução (para o Claude Code rodar em sequência)

1. `wrangler kv namespace create FLOWNC_PAINEL` — criar namespace.
2. Popular a chave inicial `flownc:painel` com o conteúdo de `schema-estado.json`.
3. Criar o Worker (`wrangler init` ou projeto existente) com as 3 rotas do §2.
4. `wrangler secret put PAINEL_SENHA` e `wrangler secret put PAINEL_TOKEN_AGENTE`.
5. Publicar o Worker (`wrangler deploy`).
6. Publicar o painel estático no Cloudflare Pages, apontando o `fetch()` do JS para
   a URL do Worker.
7. Testar: login humano pelo navegador; leitura via `curl` com o token de agente.
8. Registrar a URL final e o protocolo de leitura/escrita em um novo doc
   `docs/operacional/PROTOCOLO-PAINEL-GESTAO.md`, referenciado no §18 do
   `CONTEXTO-FLOWNC.md`.

## 7. Fora de escopo desta primeira versão

- Múltiplos usuários/permissões.
- Histórico de versões do JSON (undo) — se necessário depois, KV suporta
  versionamento simples via chaves datadas (`flownc:painel:2026-07-21`) como
  snapshot antes de cada escrita.
- Notificações/alertas automáticos.
