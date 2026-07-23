# Plano — Colocar o Painel de Gestão FlowNC no ar (Cloudflare)

status: pronto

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

Cada passo abaixo tem um verbo só e um critério de conclusão mensurável. Executar em ordem — as dependências entre passos: o passo 2 (`_auth.js`) precisa existir antes dos passos 4 e 5, que importam funções dele; o passo 6 (`wrangler.toml`) precisa existir antes do passo 7, que edita o campo `id` dele; o passo 12 (deploy) precisa que os passos 1-8 estejam concluídos (todos os arquivos da pasta `deploy/` prontos e o KV semeado) e os passos 9-10 (secrets cadastrados) — sem os secrets, os passos 13-18 de verificação falham.

1. **Copiar** `docs/painel_adm/FlowNC-Painel-v4.html` para `docs/painel_adm/deploy/index.html` (conteúdo idêntico, sem editar nada — os caminhos relativos já estão certos).
   Critério de conclusão: `docs/painel_adm/deploy/index.html` existe e seu conteúdo é byte-a-byte igual ao de `FlowNC-Painel-v4.html`.
   Se falhar (`diff` acusa divergência): copiar de novo, não editar manualmente — qualquer edição manual aqui é sinal de erro, o HTML não deveria mudar neste passo.

2. **Criar** `docs/painel_adm/deploy/functions/api/_auth.js`, exportando as funções `getSessionTokenFromCookie` e `verificarAutenticacao`, portadas sem alteração de lógica das linhas 170-182 e 184-204 de `docs/painel_adm/worker.js`.
   Critério de conclusão: o arquivo existe, exporta as duas funções (`export function getSessionTokenFromCookie` e `export async function verificarAutenticacao`), e o corpo de cada uma é idêntico ao do `worker.js` (só a linha `export` foi adicionada).
   Se falhar (`node --check` acusa erro de sintaxe): revisar o arquivo linha a linha contra o `worker.js`; não seguir para o passo 3 com este arquivo quebrado — os passos 3-5 importam dele.

3. **Criar** `docs/painel_adm/deploy/functions/api/login.js`, exportando `onRequestPost`, portando o bloco de login das linhas 28-60 de `worker.js` (lê `senha` do body JSON, compara com `env.PAINEL_SENHA`, gera `crypto.randomUUID()`, grava `session:<token>` no KV `env.FLOWNC_PAINEL` com `expirationTtl: 604800`, responde com header `Set-Cookie: session_token=<token>; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=604800`).
   Critério de conclusão: o arquivo existe, exporta `async function onRequestPost({ request, env })`, e cobre os 2 casos de resposta do `worker.js` original — senha correta (200 + cookie) e senha errada (401).
   Se falhar (`node --check` acusa erro): revisar contra as linhas 28-60 do `worker.js`; não seguir para o deploy (passo 12) com esse arquivo quebrado.

4. **Criar** `docs/painel_adm/deploy/functions/api/logout.js`, exportando `onRequestPost`, portando o bloco de logout das linhas 63-78 de `worker.js` (lê o token via `getSessionTokenFromCookie` importado de `_auth.js`, apaga `session:<token>` do KV, responde com `Set-Cookie: session_token=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0`).
   Critério de conclusão: o arquivo existe e exporta `async function onRequestPost({ request, env })` que importa `getSessionTokenFromCookie` de `./_auth.js`.
   Se falhar (`node --check` acusa erro): revisar contra as linhas 63-78 do `worker.js`; não seguir para o deploy com esse arquivo quebrado.

5. **[CRÍTICO] Criar** `docs/painel_adm/deploy/functions/api/estado.js`, exportando `onRequestGet` e `onRequestPost`:
   - `onRequestGet`: portar o bloco GET das linhas 93-112 de `worker.js` — chama `verificarAutenticacao` importado de `_auth.js`, se inválido responde 401; senão lê a chave `flownc:painel` do KV `env.FLOWNC_PAINEL`, se vazia responde 404, senão calcula `estado.analytics` com a função `calcularAnalytics` (portar das linhas 206-249 para dentro deste arquivo) e retorna o JSON com status 200.
   - `onRequestPost`: primeiro chamar `verificarAutenticacao` (importado de `_auth.js`, mesma chamada do `onRequestGet` acima) — se inválido, responder 401 e parar. Se válido, portar o bloco POST das linhas 115-151 de `worker.js` **sem alterar a lista de campos**: se `verificarAutenticacao` retornou `tipo === 'agente'`, sobrescrever só `gates`, `itens`, `dividas_sincronia`, `historico_sessoes`; se retornou `tipo === 'humano'`, sobrescrever esses 4 campos mais `roadmap` e `pendencias`. Gravar `atualizado_por` e `atualizado_em`, remover `analytics` do objeto antes do `env.FLOWNC_PAINEL.put`.
   Critério de conclusão: o arquivo existe, exporta as 2 funções, `onRequestPost` tem os 2 branches (`isAgente` / humano) com a lista de campos exata acima, e nenhum header CORS das linhas 14-20 de `worker.js` foi portado.
   [CRÍTICO] porque a lista de campos é a barreira de segurança que impede o agente de escrever fora do escopo dele (`roadmap`/`pendencias` são só do humano). Se falhar (lista de campos divergir do `worker.js`, ou `node --check` acusar erro): não fazer deploy com esse arquivo; comparar campo a campo com as linhas 123-138 do `worker.js` antes de prosseguir.

6. **Criar** `docs/painel_adm/deploy/wrangler.toml` com o conteúdo:
   ```toml
   name = "flownc-painel"
   pages_build_output_dir = "."
   compatibility_date = "2026-07-03"
   [[kv_namespaces]]
   binding = "FLOWNC_PAINEL"
   id = "<preencher no passo 7>"
   ```
   Critério de conclusão: o arquivo existe com esses 4 campos; o valor de `id` pode ficar como placeholder até o passo 7 rodar.
   Se falhar (arquivo não existe ou falta algum campo): recriar a partir deste template; não inventar campos além dos 4 listados.

7. **Rodar** `wrangler kv namespace create FLOWNC_PAINEL` e **colar** o `id` retornado no campo `id` de `docs/painel_adm/deploy/wrangler.toml` (substituindo o placeholder do passo 6).
   Critério de conclusão: o comando retorna um `id` (string hexadecimal) e esse mesmo valor aparece no `wrangler.toml`.
   Se falhar (comando retorna erro de autenticação): rodar `wrangler login` primeiro (nota do HANDOFF: token OAuth pode ter expirado) e repetir o comando. Se falhar por namespace já existir: rodar `wrangler kv namespace list` e reaproveitar o `id` existente em vez de criar outro.

8. **Rodar** `wrangler kv key put --namespace-id=<id do passo 7> "flownc:painel" --path=docs/painel_adm/schema-estado.json` para semear o estado inicial.
   Critério de conclusão: o comando retorna sucesso (sem erro); `wrangler kv key get --namespace-id=<id> "flownc:painel"` devolve o mesmo JSON de `schema-estado.json`.
   Se falhar (comando retorna erro, ou o `get` não bate com o arquivo): não prosseguir para o deploy — sem estado semeado, o painel responde 404 em `/api/estado` (passo 15 vai falhar). Repetir o `put` antes de seguir.

9. **[CRÍTICO] Gerar** um valor aleatório para `PAINEL_SENHA` — `openssl rand -base64 24` (Bash) ou, se `openssl` não estiver disponível (comum em PowerShell puro no Windows), `[Convert]::ToBase64String((1..24 | ForEach-Object { Get-Random -Maximum 256 }))` (PowerShell) — e **cadastrar** com `wrangler pages secret put PAINEL_SENHA --project-name flownc-painel` (o comando pede o valor via stdin).
   Critério de conclusão: `wrangler pages secret list --project-name flownc-painel` lista `PAINEL_SENHA` na saída.
   [CRÍTICO] porque é a credencial de acesso do Mestre ao painel. Se falhar (comando retorna erro, ou o secret não aparece na listagem): não prosseguir para o passo 11 (entrega ao Mestre) com um valor não confirmado — gerar um novo valor e repetir o cadastro.

10. **[CRÍTICO] Gerar** um valor aleatório para `PAINEL_TOKEN_AGENTE` (mesmo comando do passo 9, rodado de novo para um valor diferente) e **cadastrar** com `wrangler pages secret put PAINEL_TOKEN_AGENTE --project-name flownc-painel`.
    Critério de conclusão: `wrangler pages secret list --project-name flownc-painel` lista `PAINEL_TOKEN_AGENTE` na saída.
    [CRÍTICO] porque é a credencial que os agentes usam para escrever no KV. Mesma parada segura do passo 9 se falhar.

11. **[CRÍTICO] Entregar** ao Mestre, num bloco de código, os 2 valores gerados nos passos 9 e 10 (senha e token) — é a única cópia legível deles, não ficam salvos em nenhum arquivo do repo.
    Critério de conclusão: mensagem enviada ao Mestre contém os 2 valores em texto plano dentro de um bloco de código.
    [CRÍTICO] porque é a única oportunidade de capturar os valores — depois de cadastrados no Cloudflare, os secrets não podem ser lidos de volta (só sobrescritos). Se esquecer de entregar antes de fechar a sessão: gerar novos valores e repetir os passos 9-11 (não há como recuperar os antigos).

12. **[CRÍTICO] Rodar**, de dentro de `docs/painel_adm/deploy/`, o comando `npx wrangler pages deploy . --project-name flownc-painel`.
    Critério de conclusão: o comando termina sem erro e imprime uma URL `https://flownc-painel*.pages.dev` (ou o domínio customizado, se configurado).
    [CRÍTICO] porque é o passo que efetivamente publica o painel. Se falhar (erro de autenticação): rodar `wrangler login` e repetir. Se falhar por erro de sintaxe em algum `functions/api/*.js`: voltar ao passo correspondente (2-5), corrigir, e só depois repetir o deploy — não fazer deploy parcial.

13. **Abrir** a URL do passo 12 no navegador e **confirmar** que aparece a tela de login (não um erro 404/500).
    Critério de conclusão: a página carrega e mostra o formulário de senha, sem erro no console do navegador relacionado a `/api/*`.
    Se falhar (404/500, ou tela em branco): abrir o console do navegador e o log do Cloudflare Pages (`wrangler pages deployment tail`); não passar para o passo 14 com login quebrado.

14. **Digitar** a senha gerada no passo 9 na tela de login e **confirmar** que o painel libera a interface principal.
    Critério de conclusão: após enviar a senha correta, a tela muda da tela de login para o dashboard (sem reload manual).
    Se falhar (401 mesmo com a senha certa, ou tela não muda): checar se `PAINEL_SENHA` foi cadastrado no projeto certo (`flownc-painel`, passo 9) e se `login.js` (passo 3) está lendo `env.PAINEL_SENHA` corretamente; parar aqui e reportar ao Mestre em vez de tentar senhas alternativas.

15. **Verificar** que o dashboard mostra os analytics calculados a partir do `schema-estado.json` semeado no passo 8 (progresso %, gate atual, contadores de itens).
    Critério de conclusão: os números exibidos no dashboard batem com os dados de `docs/painel_adm/schema-estado.json` (gate atual = 6/Implantação, conforme o schema atual).
    Se falhar (dashboard vazio ou com erro): confirmar que o passo 8 (seed do KV) realmente persistiu — rodar de novo o `wrangler kv key get` do passo 8; se os dados batem lá mas não no dashboard, o bug está em `estado.js` (passo 5).

16. **Clicar** num gate ou salvar uma alteração no painel e **confirmar** persistência.
    Critério de conclusão: após recarregar a página (F5) e logar de novo, a alteração feita continua visível — confirma que `POST /api/estado` gravou no KV.
    Se falhar (alteração some ao recarregar): checar o `onRequestPost` de `estado.js` (passo 5) — provável causa é a lista de campos não incluir o que foi editado, ou erro silencioso no `env.FLOWNC_PAINEL.put`.

17. **Clicar** em Logout e **confirmar** retorno à tela de login.
    Critério de conclusão: após o clique, a tela volta a mostrar o formulário de senha, e um novo `GET /api/estado` sem login responde 401.
    Se falhar (sessão continua válida após logout): checar se `logout.js` (passo 4) está de fato apagando a chave `session:<token>` do KV.

18. **[CRÍTICO] Rodar** `curl -H "Authorization: Bearer <token do passo 10>" https://<url-do-passo-12>/api/estado` e **confirmar** que retorna o JSON do estado sem precisar de cookie.
    Critério de conclusão: a resposta do `curl` tem status 200 e corpo JSON válido contendo a chave `analytics`.
    [CRÍTICO] porque valida que o caminho de autenticação dos agentes (usado no dia a dia para atualizar o painel) funciona antes de ser adotado como prática. Se falhar (401 ou erro): checar se `PAINEL_TOKEN_AGENTE` foi cadastrado (passo 10) e se `verificarAutenticacao` (`_auth.js`, passo 2) está comparando corretamente contra `env.PAINEL_TOKEN_AGENTE`.

19. **Confirmar** no painel do Cloudflare (dashboard web) que o projeto `flownc-painel` aparece como projeto Pages separado de `flownc-site`.
    Critério de conclusão: os dois projetos aparecem como entradas distintas na lista de projetos Pages da conta.
    Se falhar (só existe um projeto, ou os dois nomes se confundem): checar se o `--project-name flownc-painel` foi passado em todos os comandos wrangler dos passos 6-12; se o deploy foi parar dentro de `flownc-site` por engano, criar o projeto `flownc-painel` do zero e repetir o deploy — não renomear o projeto errado.

20. **Adicionar** uma linha em `docs/painel_adm/PROTOCOLO-PAINEL-GESTAO.md` informando que o token Bearer dos agentes está no secret `PAINEL_TOKEN_AGENTE` do projeto Cloudflare Pages `flownc-painel` (sem escrever o valor do token no arquivo).
    Critério de conclusão: a linha existe no arquivo e não contém o valor literal do token, só a referência de onde encontrá-lo.
    Se falhar (o arquivo não existe): criar a seção "Onde encontrar o token" no topo do documento em vez de deixar de registrar a referência.

21. **Mover** `docs/painel_adm/FlowNC-Painel-v3.html` e `docs/painel_adm/worker.js` para `docs/painel_adm/_arquivo/` via `git mv`, desde que os passos 13-19 (verificação end-to-end) tenham passado sem falha.
    Critério de conclusão: os 2 arquivos não existem mais em `docs/painel_adm/` e existem em `docs/painel_adm/_arquivo/`. Se algum dos passos 13-19 falhou e os arquivos ainda são necessários para depurar, pular este passo e reportar ao Mestre em vez de mover.
    Se falhar (`git mv` retorna erro): confirmar que `docs/painel_adm/_arquivo/` existe (`mkdir` se não existir) e repetir; nunca usar `rm`/exclusão direta — só `git mv`, que preserva histórico e é reversível com `git mv` de volta.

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

Ver passos 13-19 em "Passos de implementação" (URL abre → login → dashboard com analytics → persistência → logout → token do agente → isolamento dos projetos Cloudflare).
