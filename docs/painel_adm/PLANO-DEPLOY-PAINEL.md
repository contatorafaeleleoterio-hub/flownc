# Plano — Colocar o Painel de Gestão FlowNC no ar (Cloudflare)

## Contexto

O Painel de Gestão V4 (`docs/painel_adm/`) está pronto como arquivos, mas **desconectado**: a página HTML abre e cai direto no login porque não existe back-end no ar pra responder. Foi construído para viver na Cloudflare em 3 peças (página + Worker/API + banco KV), mas o deploy nunca foi feito e **faltam os arquivos de configuração** (`wrangler.toml`, binding do KV) e a **adaptação do código** ao padrão real do projeto.

Objetivo: painel funcional e seguro no ar, isolado do site de vendas, custo **R$ 0** (cabe folgado no plano gratuito da Cloudflare — dezenas de requisições/dia contra limites de 100 mil/dia).

Decisões já fechadas com o Mestre:
- **Hospedagem = projeto Pages próprio** (ex.: `flownc-painel.pages.dev`), isolado do site — mais seguro e profissional.
- **Segredos = eu gero senha + token aleatórios e entrego ao Mestre** no fim.

## Descoberta técnica que molda o plano

O `worker.js` de hoje é um **Worker isolado** (`export default { fetch }`). Mas o projeto inteiro (site do FlowNC) já roda em **Cloudflare Pages + Functions**: cada rota é um arquivo `functions/api/X.js` que exporta `onRequestGet`/`onRequestPost` (ver `docs/site/functions/api/lead.js`). A página do painel chama `/api/estado`, `/api/login`, `/api/logout` com **caminhos relativos** (`FlowNC-Painel-v4.html` linhas 638, 678, 701, 739).

→ Se eu subisse o Worker isolado (domínio diferente), os caminhos relativos quebrariam e o cookie `HttpOnly SameSite=Strict` não colaria entre domínios. **A solução correta é converter o `worker.js` para o formato Pages Functions** — aí a página e a API vivem no mesmo domínio, tudo relativo, sem CORS nem gambiarra. Mesmo padrão comprovado do site.

## Estrutura nova (novo projeto isolado)

Criar uma pasta de deploy própria do painel, ex.: `docs/painel_adm/deploy/`:

```
docs/painel_adm/deploy/
  index.html                 # = FlowNC-Painel-v4.html (renomeado; é o entrypoint do Pages)
  wrangler.toml              # config do projeto Pages "flownc-painel" + binding KV
  functions/api/
    login.js                 # onRequestPost  → confere senha, cria sessão no KV, seta cookie
    logout.js                # onRequestPost  → apaga sessão
    estado.js                # onRequestGet (lê+calcula analytics) / onRequestPost (grava)
    _auth.js                 # helper compartilhado: verificarAutenticacao + cookie parse
```

O `worker.js` atual vira a **fonte** dessa conversão (a lógica já existe e está correta): as 4 rotas, a distinção humano×agente no POST, e `calcularAnalytics`. Só muda o "invólucro" (de `fetch(request,env,ctx)` para `onRequestGet/Post({request,env})`).

## Passos de implementação

1. **Montar a pasta de deploy** — copiar `FlowNC-Painel-v4.html` → `deploy/index.html` (sem alterar o HTML: os caminhos relativos já estão certos).

2. **Converter `worker.js` → Pages Functions** (4 arquivos acima):
   - `_auth.js`: portar `getSessionTokenFromCookie` + `verificarAutenticacao` (token Bearer do agente OU cookie de sessão do humano).
   - `login.js`: portar a rota de login (valida `env.PAINEL_SENHA`, gera `crypto.randomUUID()`, grava `session:<token>` no KV com TTL 7 dias, seta cookie `HttpOnly Secure SameSite=Strict`).
   - `logout.js`: apaga a sessão + expira o cookie.
   - `estado.js`: `onRequestGet` lê `flownc:painel`, injeta `calcularAnalytics` on-the-fly; `onRequestPost` faz o merge por seção respeitando a regra humano (edita tudo) × agente (só gates/itens/dividas/historico).
   - Binding do KV: no site é `env.DB` (D1); aqui será `env.FLOWNC_PAINEL` (KV), conforme o `worker.js` já referencia.

3. **Criar `wrangler.toml`** (espelhando o do site em `docs/site/wrangler.toml`):
   ```toml
   name = "flownc-painel"
   pages_build_output_dir = "."
   compatibility_date = "2026-07-03"
   [[kv_namespaces]]
   binding = "FLOWNC_PAINEL"
   id = "<sai do passo 4>"
   ```

4. **Criar o namespace KV** e semear o estado inicial:
   - `wrangler kv namespace create FLOWNC_PAINEL` → colar o `id` gerado no `wrangler.toml`.
   - Semear a chave `flownc:painel` com o conteúdo de `schema-estado.json` (o painel dá 404 sem estado inicial): `wrangler kv key put --namespace-id=<id> "flownc:painel" --path=docs/painel_adm/schema-estado.json`.

5. **Cadastrar os 2 segredos** (eu gero os valores aleatórios):
   - `wrangler pages secret put PAINEL_SENHA --project-name flownc-painel`
   - `wrangler pages secret put PAINEL_TOKEN_AGENTE --project-name flownc-painel`
   - Entregar os valores ao Mestre num bloco de código no fim.

6. **Deploy** — de dentro de `docs/painel_adm/deploy/`:
   `npx wrangler pages deploy . --project-name flownc-painel`
   (mesmo comando do site, confirmado no HANDOFF de deploy da LP v4).

7. **Verificação end-to-end** (ver seção abaixo).

8. **Guardar o token do agente** onde os agentes acham — anotar em `docs/painel_adm/PROTOCOLO-PAINEL-GESTAO.md` **como referência de onde está** (não o valor em si; o valor fica só no secret e no bloco entregue ao Mestre).

9. **Higiene do repo**: a v3 (`FlowNC-Painel-v3.html`) e o `worker.js` original ficam como estão (histórico), ou movo a v3 pra `_arquivo/` — decisão de 1 linha na hora, com o "pode seguir" valendo como confirmação.

## Arquivos a criar/modificar

- **Criar**: `docs/painel_adm/deploy/index.html`, `deploy/wrangler.toml`, `deploy/functions/api/{login,logout,estado,_auth}.js`.
- **Referência/fonte** (não muda): `docs/painel_adm/worker.js`, `schema-estado.json`, `FlowNC-Painel-v4.html`.
- **Atualizar**: `docs/painel_adm/GUIA-PAGINAS-PAINEL.md` (URL real + que virou Pages Functions), `HANDOFF.md`.
- **Padrão reaproveitado de**: `docs/site/wrangler.toml`, `docs/site/functions/api/lead.js`.

## Custo

**R$ 0/mês.** Plano gratuito Cloudflare: Workers/Functions 100 mil req/dia, KV 100 mil leituras + 1.000 escritas/dia, Pages ilimitado. Uso real do painel = dezenas de requisições/dia.

## Versão do app

**Não bumpa** a versão (`flownc/core/beta_guard.py`): nada em `flownc/` nem no contrato visual `01` é tocado — é ferramenta administrativa/doc, igual às sessões anteriores do painel.

## Verificação end-to-end

1. `wrangler pages deploy` retorna a URL → abrir no navegador.
2. **401 → tela de login** aparece (sem estado/sessão). Digitar a senha gerada → login OK, interface principal libera.
3. **Dashboard** mostra os analytics calculados (progresso %, gate atual = 6/Implantação, contadores de itens) a partir do `schema-estado.json` semeado.
4. Clicar num gate / salvar uma alteração → `POST /api/estado` grava; recarregar confirma persistência.
5. **Logout** → volta pra tela de login.
6. **Teste do token do agente**: `curl -H "Authorization: Bearer <token>" .../api/estado` retorna o JSON sem cookie (valida o caminho dos agentes).
7. Confirmar no painel Cloudflare que o projeto `flownc-painel` está separado do `flownc-site` (isolamento).
