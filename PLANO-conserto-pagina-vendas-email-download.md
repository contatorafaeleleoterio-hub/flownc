# Plano — Consertar página de vendas: e-mail não chega + download instantâneo no desktop

```
status: pronto
etapas_de_refino: 5/5 (disambiguate · atomize · resilience · validate)
```

## Contexto
A página de vendas do FlowNC (`docs/site/`, Cloudflare Pages + Functions + D1) tem dois problemas:

1. **E-mail com o link não chega ao lead.** O próprio código explica a causa (`functions/api/lead.js:53-56`): enquanto o remetente do Resend for o padrão `onboarding@resend.dev` (sem domínio verificado), **o Resend só entrega e-mail para o dono da conta**. O e-mail interno (aviso ao Mestre) chega; o de boas-vindas com o link pro lead **não sai**. Correção real = domínio verificado no Resend + variável `LEAD_FROM`.

2. **Desktop não baixa nada na hora.** Hoje o fluxo é igual pra desktop e celular: manda o e-mail e mostra "o link tá no seu e-mail" (`assets/lp-v4/js/lp-v4.js:172`). O pedido: no **desktop Windows**, ao digitar o e-mail e clicar, o download começa **na hora**, o botão vira **"Baixar agora"**, e o link **também** vai por e-mail (garantia). No **celular/tablet/Mac**, tudo continua como está (link só por e-mail).

**Decisões do Mestre:** tem domínio pra verificar no Resend · copy do botão desktop = "Baixar agora".

Arquivos ativos do site: `index.html` (form em `#baixar`), `assets/lp-v4/js/lp-v4.js` (JS real), `assets/lp-v4/css/lp-v4.css`, `functions/api/lead.js` (backend), `wrangler.toml`. **Não editar** (cópias/código morto): `js/main.js`, `js/mobile.js`, `js/script.js`, e as pastas `_refino/` (cópia completa do index+css!), `v2/`, `v3/`, `_paginas-arquivadas/`. `mobile.html` é só redirect.

**Fato confirmado:** o release `v4.0.1-beta` existe e tem o asset `FlowNC-Beta-4.0.1.zip` (224.169.874 bytes ≈ **214 MiB**) — o link não está quebrado.

**Auditoria (2026-07-29):** plano revisado por um segundo agente e depois auditado ponto a ponto no código real (`lead.js`, `lp-v4.js`, `lp-v4.css`, `index.html`, `wrangler.toml`, doc oficial da Cloudflare, `gh release view`). Todas as afirmações da revisão se confirmaram no código. Nenhum defeito novo encontrado.

**Refino (2026-07-29):** etapa 2 (`/plan-disambiguate`) corrigiu 5 ambiguidades — incluindo a ordem dos campos do `_redirects`, que estava errada. Etapa 3 (`/plan-atomize`) reescreveu a execução nos **28 passos atômicos** abaixo: um verbo por passo, um critério de conclusão verificável cada. Etapa 4 (`/plan-resilience`) adicionou, em cada passo, o que fazer se der errado, e marcou `[CRÍTICO]` os passos cujo erro tem raio de explosão maior (quebram o site inteiro, o deploy, ou travam outros passos). Etapa 5 (`/plan-validate`) releu tudo simulando um agente sem capacidade de inferência e fechou 8 lacunas — a maior delas: os comandos `grep` do plano não existem no PowerShell (shell primário deste projeto) e os testes D2-D5 exigem um navegador que o agente não tem. Ambas viraram os **Pré-requisitos de execução** logo abaixo. **Plano pronto para execução por qualquer agente.**

**Como ler um passo:** `Ação` = o que fazer (um verbo só) · `Onde` = arquivo/comando exato · `Pronto quando` = o teste objetivo que fecha o passo, e só depois dele seguir pro próximo · `Se falhar` = o que fazer antes de tentar de novo ou de avançar. Nenhum passo depende de interpretação: se o critério não bate, o passo não está pronto.

**Convenção de números de linha:** todos os números citados são do estado do repo em 2026-07-29, **antes** de qualquer edição deste plano. Depois do primeiro passo que altera um arquivo, os números seguintes daquele arquivo saem do lugar — localizar pelo trecho de código citado, nunca pelo número puro.

**Nota de raio de explosão (JS/Functions):** `lp-v4.js` é um único `<script defer>` sem módulos — um erro de sintaxe em qualquer trecho quebra **toda** a interatividade da página (menu, vídeo, animação de G-code, formulário), não só o pedaço editado. `lead.js` é a única Function do site — um erro de sintaxe ali derruba `POST /api/lead` inteiro (ou impede o deploy de publicar as Functions). Por isso, depois de qualquer edição nesses dois arquivos, rodar `npx wrangler pages dev .` (dentro de `docs/site/`) e conferir que o terminal não mostra erro de build **antes** de seguir pro próximo passo — vale como parte do "Se falhar" de todo passo que toca esses arquivos, mesmo quando não repetido por extenso.

---

## Pré-requisitos de execução (ler antes do passo A1)

**1. Onde rodar cada comando — são duas pastas diferentes.** O plano usa duas convenções, e trocá-las faz o comando falhar com "arquivo não encontrado":
- **Comandos `grep`** (todos os "Pronto quando") → rodar a partir da **raiz do repositório** (`C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc`), porque os caminhos citados começam em `docs/site/...`.
- **Comandos `npx wrangler`** (A2, A3, D1, D5, D6, D7) → rodar de dentro de **`docs/site/`**, porque dependem do `wrangler.toml` que mora lá.

**2. `grep` não existe no PowerShell.** O shell primário deste projeto é PowerShell, que não tem `grep`. Rodar os comandos de verificação de uma destas formas (equivalentes):
- **Ferramenta `Grep` do agente** (preferido — é o caminho nativo e já devolve contagem/linhas).
- **Bash tool / Git Bash** — aí os `grep -n` / `grep -c` do plano funcionam literalmente como escritos.
- **PowerShell**, traduzindo: `grep -c "texto" arquivo` vira `(Select-String -Path arquivo -Pattern "texto").Count`; `grep -n` vira `Select-String -Path arquivo -Pattern "texto"` (já mostra o número da linha).

**3. Quem faz os testes de navegador.** Os passos **D2, D3, D4 e D5** exigem abrir a página, clicar no botão e olhar o download acontecer — o agente **não tem navegador**. O agente sobe o servidor (D1), entrega a URL local ao Mestre em bloco de código, e o Mestre roda o checklist de cada passo e responde o resultado. O agente só marca D2-D5 como concluídos com a resposta do Mestre — nunca por presunção.

**4. `wrangler pages dev` prende o terminal.** O comando fica rodando em primeiro plano até ser interrompido. Rodar em background (ou em um segundo terminal), senão a sessão trava esperando ele terminar.

**5. Ordem entre A1 e B2 (os dois editam `lead.js`).** Seguindo a ordem da tabela de execução (bloco 1 antes do bloco 2), A1 edita as linhas 64-72 e B2 as linhas 57-62 — como B2 é *acima*, os números de A1 não deslocam nada relevante. Se, por qualquer motivo, B2 for feito antes de A1, os números de A1 sobem ~1 linha: localizar pelo trecho de código, não pelo número.

---

# Parte A — E-mail passa a chegar de verdade

### A1. [CRÍTICO] EDITAR `enviar()` para checar a resposta do Resend
**Por quê:** hoje o backend é cego — `enviar()` (`lead.js:64-72`) devolve a resposta do `fetch` e **ninguém checa `res.ok`**. O Resend recusa com **403 + JSON**, o que não lança exceção: os `catch` de `lead.js:102` e `lead.js:114` **nunca disparam** e nada vai pro log. Sem isso, todo teste de entrega vira adivinhação.

**Onde:** `docs/site/functions/api/lead.js`, linhas 64-72.

**Substituir exatamente:**
```js
    const enviar = (payload) =>
      fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
```
**por:**
```js
    const enviar = async (payload) => {
      const res = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
      if (!res.ok) console.error('lead: Resend recusou', res.status, await res.text());
      return res;
    };
```

**Pronto quando:** `grep -n "Resend recusou" docs/site/functions/api/lead.js` retorna exatamente 1 linha, e `grep -n "const enviar = async" docs/site/functions/api/lead.js` retorna 1 linha.

**Se falhar:** se `npx wrangler pages dev .` acusar erro de sintaxe, é chave `{`/`}` ou parêntese sobrando/faltando na troca de `const enviar = (payload) =>` (arrow function curta) para `const enviar = async (payload) => { ... }` (com corpo em bloco). Reverter para o texto "Substituir exatamente" citado acima e reaplicar. Não seguir para A2 com erro de build pendente — esse arquivo é a única Cloudflare Function do site (nota de raio de explosão no topo do plano).

---

### A2. LISTAR os secrets do projeto para confirmar a `RESEND_API_KEY`
**Onde:** terminal, dentro de `docs/site/`:
```bash
npx wrangler pages secret list --project-name flownc-site
```

**Pronto quando:** a saída do comando foi lida e classificada em um dos dois casos: (a) `RESEND_API_KEY` aparece na lista → pular o passo A3; (b) não aparece → executar A3.

**Se falhar:** se o comando der erro de autenticação/sessão expirada, rodar `npx wrangler login` e repetir. Se der erro de projeto não encontrado, conferir se está mesmo dentro de `docs/site/` (o `--project-name flownc-site` depende do `wrangler.toml` local). Esse passo não bloqueia B1-C5, que não dependem dele.

---

### A3. SOLICITAR ao Mestre a criação do secret `RESEND_API_KEY` *(só se A2 caiu no caso b)*
**Por quê:** é a credencial da conta Resend do Mestre. O agente não tem esse valor, não deve inventá-lo nem criar conta nova.

**Ação:** pedir ao Mestre que rode ele mesmo, dentro de `docs/site/`:
```bash
npx wrangler pages secret put RESEND_API_KEY --project-name flownc-site
```
(o comando pede o valor por prompt interativo, sem ecoar no terminal). Alternativa: receber o valor por canal seguro fora do chat e rodar o comando.

**Pronto quando:** `npx wrangler pages secret list --project-name flownc-site` passa a listar `RESEND_API_KEY`.

**Se falhar:** se o Mestre não tiver a chave à mão agora (ex.: nunca criou conta Resend), não travar a sessão — seguir com os blocos 2-4 (B1-D5, que não dependem de secret) e retomar A3 numa sessão futura. Sem essa chave, nenhum e-mail sai (nem o interno), mas o download instantâneo (Parte B) funciona igual.

---

### A4. CONSULTAR os nameservers de `flownc.com.br` *(define onde os registros de DNS vão entrar)*
**Onde:** terminal:
```bash
nslookup -type=ns flownc.com.br
```

**Pronto quando:** a resposta foi lida e o destino do DNS está decidido entre dois casos: (a) nameservers do **registro.br** → registros entram em registro.br → Painel → DNS → Editar zona; (b) nameservers `*.ns.cloudflare.com` → registros entram no Cloudflare Dashboard → DNS → Records. Esse é o passo que mais trava — não avançar sem a resposta.

**Se falhar:** se o comando não resolver nada (erro de rede/timeout), repetir forçando um resolver público: `nslookup -type=ns flownc.com.br 1.1.1.1`. Se mesmo assim não resolver, o domínio pode não estar registrado ou ainda estar propagando — confirmar com o Mestre antes de seguir pra A5.

---

### A5. ADICIONAR o domínio `flownc.com.br` no painel do Resend — **Mestre**
**Onde:** painel do Resend → "Domains" → "Add Domain" → `flownc.com.br`.

**Pronto quando:** a tela do Resend exibe a lista de registros a publicar (SPF/`MX` e DKIM) para esse domínio.

**Se falhar:** se o Resend recusar (domínio já cadastrado em outra conta, formato inválido) → não recriar nem tentar contornar; o Mestre confirma se o domínio já foi adicionado em outro lugar antes de prosseguir.

---

### A6. PUBLICAR os registros SPF e DKIM no DNS — **Mestre**
**Onde:** o painel definido em A4 (registro.br **ou** Cloudflare DNS). Copiar os registros exatamente como o Resend gerou em A5.

**Pronto quando:** `nslookup -type=txt flownc.com.br` retorna o TXT de SPF gerado pelo Resend (propagação pode levar minutos).

**Se falhar:** se não aparecer nos primeiros minutos, não é falha — DNS pode levar até 24h pra propagar. Reconferir com `nslookup -type=txt flownc.com.br 1.1.1.1` (resolver público, ignora cache local) antes de reportar problema. Só investigar erro de digitação nos registros se passar de 24h sem propagar.

---

### A7. PUBLICAR o registro DMARC no DNS — **Mestre**
**Por quê:** o Gmail exige política DMARC para remetente novo — na prática não é opcional.

**Onde:** mesmo painel de A6. Criar registro TXT:
- Nome: `_dmarc.flownc.com.br`
- Valor: `v=DMARC1; p=none; rua=mailto:contato.flownc@gmail.com`

**Pronto quando:** `nslookup -type=txt _dmarc.flownc.com.br` retorna exatamente essa string.

**Se falhar:** mesma lógica de propagação de A6 — aguardar antes de reportar. Se o valor voltar diferente do publicado, conferir se não foi salvo com aspas extras ou espaço a mais (erro comum de copiar/colar em painel de DNS).

---

### A8. CONFIRMAR com o Mestre o status "Verified" no Resend
**Por quê:** o painel do Resend é acesso exclusivo do Mestre — o agente não tem como checar sozinho. Nunca presumir verificado.

**Pronto quando:** o Mestre responde explicitamente, nesta sessão, que o domínio `flownc.com.br` está com status **"Verified"** no Resend. Sem essa frase, o passo A9 fica bloqueado.

**Se falhar:** se o Mestre ainda não verificou (ou o Resend continua "Pending" após 24h de A6/A7 propagados) → não travar a sessão: registrar como pendente no `HANDOFF.md` e seguir só com os blocos 1-4 (que não dependem disso). Retomar A9/A10 numa sessão futura. Nunca marcar A8 como concluído sem a confirmação explícita.

> **Fora deste escopo (não fazer agora):** apontar o **site** pro `flownc.com.br`. Aqui o domínio serve só pra assinar o e-mail; a página continua em `flownc-site.pages.dev`.

---

### A9. [CRÍTICO] DEFINIR a variável `LEAD_FROM` no `wrangler.toml` *(depende de A8)*
**Onde:** `docs/site/wrangler.toml`, no bloco `[vars]` já existente (linhas 19-23). A linha `LEAD_FROM` hoje está comentada como exemplo — trocar por uma linha ativa:
```toml
[vars]
LEAD_NOTIFY_TO = "contato.flownc@gmail.com"
LEAD_FROM = "FlowNC <contato@flownc.com.br>"
```
O `reply_to` continua sendo o Gmail (`lead.js:59`) — quem responder o e-mail cai direto no Mestre, sem precisar de caixa postal no domínio novo. `lead.js:58` já lê `env.LEAD_FROM` — nenhuma mudança de código.

**Pronto quando:** `grep -n "^LEAD_FROM" docs/site/wrangler.toml` retorna exatamente 1 linha (sem `#` na frente).

**Se falhar:** TOML não perdoa aspas erradas, vírgula sobrando ou indentação incorreta — um `wrangler.toml` malformado impede **qualquer** `wrangler pages dev`/`deploy` de rodar, travando D1 e D6. Depois de editar, rodar `npx wrangler pages dev .` e conferir que sobe sem erro de parse antes de seguir. Se der erro, comparar caractere a caractere com o bloco acima (aspas duplas retas, não curvas).

---

### A10. CORRIGIR o tamanho do arquivo no corpo do e-mail
**Por quê:** `lead.js:88` diz "~211 MB". O arquivo tem 224.169.874 bytes = ~214 MiB (cálculo binário — é o que o Explorer do Windows mostra nas propriedades) ou ~224 MB decimais. "~214 MB" é o número que bate com o que o usuário Windows vê.

**Onde:** `docs/site/functions/api/lead.js:88` — trocar `Seu link de download (Windows, .zip, ~211 MB):` por `Seu link de download (Windows, .zip, ~214 MB):`.

**Pronto quando:** `grep -n "211 MB" docs/site/functions/api/lead.js` retorna zero linhas e `grep -n "214 MB"` retorna 1.

**Se falhar:** baixo risco — é troca de texto dentro de uma template string. Se o grep não bater, é só reconferir o texto exato (pode haver diferença de espaço/til). Se `wrangler pages dev` acusar erro depois dessa edição, é sinal de que uma aspa ou crase da template string foi apagada por engano — comparar com o trecho vizinho intacto.

---

### A11. PEDIR ao Mestre a conferência das variáveis no dashboard da Cloudflare
**Por quê:** com `pages_build_output_dir` no `wrangler.toml`, o arquivo vira a fonte de verdade e as variáveis definidas **no dashboard são ignoradas/sobrescritas** no deploy. Se houver alguma var setada só por lá, ela some. (Secrets não são afetados.) É checagem visual no dashboard — o agente não tem acesso.

**Onde:** Mestre → Cloudflare Dashboard → Workers & Pages → `flownc-site` → Settings → Environment variables.

**Pronto quando:** o Mestre confirma, antes do deploy (passo D6), que a lista de vars do dashboard não tem nada além do que já está no `wrangler.toml`.

**Se falhar:** se o Mestre não conseguir checar a tempo → **não rodar D6** até essa confirmação chegar, especialmente se `LEAD_FROM`/`LEAD_NOTIFY_TO` mudaram nesta sessão (A9). Adiar o deploy é mais seguro do que publicar e-mail errado em produção.

---

# Parte B — Download instantâneo no desktop Windows

### B1. [CRÍTICO] CRIAR o arquivo `docs/site/_redirects` com a URL única do release
**Por quê:** hoje a URL do release está duplicada no backend e apareceria de novo no front. Com o redirect, sai release nova = **muda 1 linha só**. Confirmado na doc oficial da Cloudflare (developers.cloudflare.com/pages/configuration/redirects/): redirects estáticos (301/302/307/308) aceitam destino externo — só o modo "Proxying" (200) é restrito a URL relativa do próprio site.

**Onde:** arquivo novo `docs/site/_redirects`, conteúdo de 1 linha:
```
/baixar.zip https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip 302
```
Ordem confirmada na doc oficial: `origem destino código` — **código sempre por último**.

**Pronto quando:** o arquivo `docs/site/_redirects` existe, tem exatamente 1 linha não vazia, e essa linha termina em ` 302`.

**Se falhar:** se em D2 o `.zip` não baixar, os dois suspeitos são: (1) ordem dos campos trocada (código não pode vir no meio) — reconferir contra o bloco acima; (2) o arquivo caiu fora da raiz de `docs/site/` (dentro de `assets/`, por exemplo) — o Cloudflare só lê `_redirects` na raiz do diretório publicado. Esse passo é a única fonte da URL de download; se ele estiver errado, toda a Parte B falha silenciosamente (sem erro no console).

---

### B2. [CRÍTICO] MOVER a constante `DOWNLOAD_URL` para fora do `if (env.RESEND_API_KEY)`
**Por quê:** hoje, sem a chave do Resend, a URL não existe em lugar nenhum do backend. E o valor passa a ser a URL curta do B1.

**Onde:** `docs/site/functions/api/lead.js`, linhas 57-62.

**Substituir exatamente:**
```js
  if (env.RESEND_API_KEY) {
    const FROM = env.LEAD_FROM || 'FlowNC <onboarding@resend.dev>';
    const REPLY_TO = env.LEAD_NOTIFY_TO || 'contato.flownc@gmail.com';
    const DOWNLOAD_URL =
      env.DOWNLOAD_URL ||
      'https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip';
```
**por:**
```js
  const DOWNLOAD_URL = env.DOWNLOAD_URL || 'https://flownc-site.pages.dev/baixar.zip';

  if (env.RESEND_API_KEY) {
    const FROM = env.LEAD_FROM || 'FlowNC <onboarding@resend.dev>';
    const REPLY_TO = env.LEAD_NOTIFY_TO || 'contato.flownc@gmail.com';
```

**Pronto quando:** `grep -n "DOWNLOAD_URL\|if (env.RESEND_API_KEY)" docs/site/functions/api/lead.js` mostra a linha do `const DOWNLOAD_URL` **antes** da linha do `if`, e `grep -c "releases/download" docs/site/functions/api/lead.js` retorna 0.

**Se falhar:** ao mover a linha pra fora do `if`, é fácil deixar uma chave `{` sobrando ou faltando. Rodar `npx wrangler pages dev .` logo depois (nota de raio de explosão no topo) — se acusar erro, contar as chaves do trecho editado contra o "por:" citado acima. Não seguir para B3 com esse arquivo quebrado: é a única Function do site.

---

### B3. ADICIONAR o atributo `data-download-url` no formulário
**Onde:** `docs/site/index.html:325` — trocar
`<form class="lead-form" data-lead-form novalidate>`
por
`<form class="lead-form" data-lead-form data-download-url="/baixar.zip" novalidate>`.

O `data-submit-label="Receber o link"` do botão (`index.html:329`) **fica como está** — o JS troca pra "Baixar agora" só quando for desktop Windows, o que evita "flash" de texto errado no celular.

**Pronto quando:** `grep -n 'data-download-url="/baixar.zip"' docs/site/index.html` retorna exatamente 1 linha.

**Se falhar:** baixo risco — é um atributo a mais numa tag existente. Se o grep não bater, reconferir se a aspa usada foi reta (`"`) e não curva, e se o valor bate exatamente com `/baixar.zip` (sem barra a mais/menos).

---

### B4. [CRÍTICO] SUBSTITUIR o bloco de declarações do formulário no JS
**Por quê (critério de "quem baixa na hora" — plataforma, não largura):** o FlowNC é `.exe` de Windows. Um iPad em 1024px de largura passaria num teste de `max-width` e baixaria 214 MB de um programa que não roda. Largura decide layout, não capacidade.

**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js`, linhas 120-124.

**Substituir exatamente:**
```js
    const email = form.querySelector('input[name="email"]');
    const hp = form.querySelector('input[name="site_url"]');
    const button = form.querySelector("button");
    const message = form.querySelector("[data-form-message]");
    const defaultLabel = button ? button.getAttribute("data-submit-label") || button.textContent : "";
```
**por:**
```js
    const email = form.querySelector('input[name="email"]');
    const hp = form.querySelector('input[name="site_url"]');
    const button = form.querySelector("button");
    const message = form.querySelector("[data-form-message]");

    const podeBaixar = /Windows/i.test(navigator.userAgent)
      && window.matchMedia("(pointer: fine)").matches;
    const downloadUrl = form.dataset.downloadUrl || "";

    let defaultLabel = button ? button.getAttribute("data-submit-label") || button.textContent : "";
    if (podeBaixar && downloadUrl) {
      defaultLabel = "Baixar agora";
      if (button) button.textContent = defaultLabel;
      document.documentElement.classList.add("is-instant-download");
    }
```
Rodando aqui — antes do `form.addEventListener("submit", ...)` — o botão já nasce com o texto certo no primeiro carregamento, não só depois de um ciclo de sucesso. `defaultLabel` vira `let` porque é reatribuída (com `const`, quebra em runtime). A classe `is-instant-download` no `<html>` é o que a Parte C usa pra trocar a copy, garantindo que **texto e comportamento nunca discordem** (um Mac em tela grande não pode ler "baixa na hora" e receber só e-mail).

**Pronto quando:** `grep -n "podeBaixar\|is-instant-download\|let defaultLabel" docs/site/assets/lp-v4/js/lp-v4.js` mostra pelo menos 1 linha de **cada um** dos 3 padrões (`podeBaixar` aparece 2x neste bloco: a declaração e o `if` — isso é esperado), e `grep -c "const defaultLabel" docs/site/assets/lp-v4/js/lp-v4.js` retorna 0.

**Se falhar:** se depois dessa edição **nenhuma** interação da página funcionar (menu, vídeo, animação de G-code, formulário — todos mudos), é erro de sintaxe neste bloco, já que `lp-v4.js` é um script único (nota de raio de explosão no topo). Abrir o console do navegador, achar a linha do erro, comparar com o "por:" citado — suspeito nº1 é `const` que ficou sem virar `let` em algum lugar, ou chave do `if` sem fechar. Reverter para o "Substituir exatamente" original se não achar rápido.

---

### B5. ALTERAR o breakpoint do campo `origem` de 700px para 640px
**Por quê:** o payload usa `max-width: 700px` (`lp-v4.js:162`), mas a troca de botão mobile/desktop no CSS é em `max-width: 640px` (`lp-v4.css:1124,1162-1163`). Entre 641px e 700px o usuário vê o botão desktop e o backend grava "mobile" — dado de origem errado no **banco D1** (tabela `leads`, coluna `origem`). *(Atenção: "D1" aqui é o banco de dados da Cloudflare, não o passo D1 deste plano.)*

**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js:162` — trocar `window.matchMedia("(max-width: 700px)")` por `window.matchMedia("(max-width: 640px)")`.

**Pronto quando:** `grep -c "max-width: 700px" docs/site/assets/lp-v4/js/lp-v4.js` retorna 0.

**Se falhar:** baixo risco — troca de um número dentro de uma string. Se o grep não bater, reconferir espaço entre `:` e `640px` (tem que ser idêntico ao CSS citado).

---

### B6. [CRÍTICO] INSERIR o disparo do download dentro do gesto do clique
**Por quê:** chamar `<a>.click()` *depois* do `await fetch` sai da janela de ativação do usuário — o Safari bloqueia e o Chrome tolera só o primeiro. O clique precisa acontecer antes de qualquer `await`.

**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js`, dentro do handler de `submit`. **Não usar número de linha** — B4 já deslocou o arquivo. Localizar por este trecho literal, que hoje fica logo no começo do handler:
```js
      if (!value || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
        setMessage("Confere o e-mail — parece incompleto.", "error");
        shakeRow();
        if (email) email.focus();
        return;
      }
```
O bloco novo entra **imediatamente depois da chave `}` que fecha esse `if`** e **antes** da linha `if (button) {` que vem em seguida (a que faz `button.disabled = true`).

**Inserir:**
```js
      if (podeBaixar && downloadUrl) {
        const a = document.createElement("a");
        a.href = downloadUrl;
        a.target = "_blank";           // nunca navega esta aba pra fora (nem em 404 do redirect)
        a.rel = "noopener";            // aba nova sem referrer pro destino
        document.body.appendChild(a);
        a.click();
        a.remove();
      }
```
Só depois disso o código monta o payload e dispara o POST — quando o clique acontece, o POST ainda nem começou (não há "requisição em voo" pra proteger; o `target="_blank"` existe pra não perder esta aba). Download e cadastro passam a ser independentes — o objetivo declarado do backend ("nunca travar a conversão").

**Pronto quando:** `grep -n 'a.click()\|const response = await fetch' docs/site/assets/lp-v4/js/lp-v4.js` mostra a linha do `a.click()` com número **menor** que a do `await fetch`.

**Se falhar:** o sintoma de posicionamento errado é silencioso — não há erro no console, só "não baixa" ou "baixa depois da resposta da API" (janela de ativação perdida no Safari). Se o `grep` do "Pronto quando" mostrar `a.click()` **depois** do `await fetch`, mover o bloco pra cima manualmente. Se `wrangler pages dev` acusar erro de sintaxe, é chave sobrando do bloco inserido — comparar com o snippet acima linha a linha.

---

### B7. BIFURCAR a mensagem de sucesso (desktop x mobile)
**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js` — era a linha 172 no estado original, mas B4 e B6 já empurraram o arquivo em ~17 linhas. **Localizar pelo texto abaixo**, não pelo número. É a única ocorrência de `setMessage(` com `"success"` no arquivo.

**Substituir:**
```js
        setMessage("Pronto! O link tá no seu e-mail. Se não chegar em 1 minuto, olhe o spam.", "success");
```
**por:**
```js
        setMessage(
          podeBaixar && downloadUrl
            ? "Baixando o FlowNC… o link também foi pro seu e-mail, como garantia."
            : "Pronto! O link tá no seu e-mail. Se não chegar em 1 minuto, olhe o spam.",
          "success"
        );
```

**Pronto quando:** `grep -c "Baixando o FlowNC" docs/site/assets/lp-v4/js/lp-v4.js` retorna 1 e o texto mobile antigo continua no arquivo (`grep -c "O link tá no seu e-mail"` retorna 1).

**Se falhar:** se a mensagem não trocar no teste D2, conferir que `podeBaixar`/`downloadUrl` (declarados em B4) estão de fato acessíveis neste ponto do arquivo — esse trecho fica dentro do mesmo `if (form) { ... }` que B4, então o escopo já deveria alcançar. Se `wrangler pages dev` acusar erro, é parêntese do operador ternário sem fechar — comparar com o snippet acima.

---

### B8. BIFURCAR o rótulo do botão no sucesso
**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js` — era a linha 177 no original; **localizar pelo texto**, não pelo número. É a única ocorrência de `"Enviado ✓"` no arquivo.

**Substituir:**
```js
          button.textContent = "Enviado ✓";
```
**por:**
```js
          button.textContent = podeBaixar && downloadUrl ? "Baixando ✓" : "Enviado ✓";
```
O `setTimeout` logo abaixo devolve `defaultLabel` ao botão — que no desktop já é "Baixar agora" por causa de B4. Nenhuma mudança extra ali.

**Pronto quando:** `grep -c "Baixando ✓" docs/site/assets/lp-v4/js/lp-v4.js` retorna 1.

**Se falhar:** baixo risco — uma linha, um ternário. Se o grep não bater, reconferir o texto exato (o `✓` é um caractere Unicode — copiar do bloco acima, não redigitar).

---

### B9. BIFURCAR a mensagem de erro
**Por quê:** hoje o `catch` (`lp-v4.js:184-192`) mostra "Não foi dessa vez", o que contradiz o download que já está rolando no desktop.

**Onde:** `docs/site/assets/lp-v4/js/lp-v4.js` — era a linha 185 no original; **localizar pelo texto**, não pelo número. É a única ocorrência de `setMessage(` com `"error"` **dentro do `catch`** (existe outra `setMessage(..., "error")` na validação do e-mail, no começo do handler — essa **não** se mexe).

**Substituir:**
```js
        setMessage("Não foi dessa vez — tente de novo ou escreva pra contato.flownc@gmail.com", "error");
```
**por:**
```js
        setMessage(
          podeBaixar && downloadUrl
            ? "O download começou. Só não consegui guardar seu e-mail — se quiser receber o aviso de versão nova, escreva pra contato.flownc@gmail.com."
            : "Não foi dessa vez — tente de novo ou escreva pra contato.flownc@gmail.com",
          "error"
        );
```

**Pronto quando:** `grep -c "O download começou" docs/site/assets/lp-v4/js/lp-v4.js` retorna 1.

**Se falhar:** mesma lógica de B7 — se a mensagem não trocar no teste D5, conferir escopo de `podeBaixar`/`downloadUrl`; se `wrangler pages dev` acusar erro, é parêntese do ternário.

---

# Parte C — Copy: sincronizar página e contrato de marketing
Com download na hora, três textos passam a mentir pra metade do público. A copy abaixo é **final e já aprovada** junto deste plano — não abrir novo ciclo de aprovação, salvo se o texto mudar em relação ao que está escrito aqui.

### C1. ADICIONAR as regras CSS que alternam a copy
**Por quê:** a troca é guiada pela classe que o JS põe no `<html>` (B4), **não** pela largura da tela — é isso que impede texto e comportamento de discordarem.

**Onde:** `docs/site/assets/lp-v4/css/lp-v4.css`, no fim do arquivo (fora de qualquer `@media`):
```css
.only-instant { display: none; }
html.is-instant-download .only-instant { display: inline; }
html.is-instant-download .only-email { display: none; }
```

**Pronto quando:** `grep -c "is-instant-download" docs/site/assets/lp-v4/css/lp-v4.css` retorna 2.

**Se falhar:** CSS não quebra o build (erro de sintaxe em CSS é ignorado silenciosamente pelo navegador) — o sintoma de erro aqui é visual: em D4, se as duas variantes aparecerem juntas ou nenhuma aparecer, reconferir se as 3 linhas foram coladas exatamente como estão, fora de qualquer bloco `@media` (senão a regra só vale em certas larguras, o que reintroduz o bug que a Parte B corrigiu).

---

### C2. SUBSTITUIR a microlinha do hero (`.cta-note`)
**Onde:** `docs/site/index.html:50`.

**De:** `<p class="cta-note">O link de download chega no seu e-mail.</p>`
**Para:**
```html
<p class="cta-note"><span class="only-email">O link de download chega no seu e-mail.</span><span class="only-instant">Baixa na hora aqui no PC — e o link vai pro seu e-mail também.</span></p>
```

**Pronto quando:** `grep -c "Baixa na hora aqui no PC" docs/site/index.html` retorna 1.

**Se falhar:** se a seção sumir ou o layout quebrar visualmente, contar as tags `<span>` abertas contra as fechadas no trecho colado — um `</span>` faltando vaza estilo pro resto da página. Reverter para o "De" citado e recolar com calma.

---

### C3. SUBSTITUIR o texto de apoio do card do formulário
**Onde:** `docs/site/index.html:324`.

**De:** `<p>Digite seu e-mail e receba o link pra baixar o FlowNC Beta.</p>`
**Para:**
```html
<p><span class="only-email">Digite seu e-mail e receba o link pra baixar o FlowNC Beta.</span><span class="only-instant">Digite seu e-mail: o download começa na hora, e o link ainda vai pro seu e-mail como garantia.</span></p>
```

**Pronto quando:** `grep -c "o download começa na hora" docs/site/index.html` retorna 1.

**Se falhar:** mesma checagem de C2 — contar `<span>` abertos/fechados.

---

### C4. SUBSTITUIR o passo 1 do "Como instalar"
**Onde:** `docs/site/index.html:241`. Frase única, serve aos dois públicos — **sem** `<span>`.

**De:** `<li><strong>Baixe o ZIP</strong> — chega no seu e-mail.</li>`
**Para:** `<li><strong>Baixe o ZIP</strong> — direto aqui no PC ou pelo link que vai pro seu e-mail.</li>`

**Pronto quando:** `grep -c "direto aqui no PC ou pelo link" docs/site/index.html` retorna 1.

**Se falhar:** baixo risco — troca de texto dentro de uma tag existente, sem `<span>` novo. Se o grep não bater, reconferir se o `<strong>Baixe o ZIP</strong>` original foi preservado (só o texto depois do travessão muda).

> Sticky CTA (`index.html:358`) e CTAs do hero (`index.html:48-49,89-90`) são âncoras pro `#baixar` — **não mudam**.

---

### C5. REGISTRAR a copy nova no contrato de marketing
**Por quê:** `docs/marketing/01-COPY-PAGINA.md` é onde mora todo texto no ar. Página e contrato divergentes = dívida.

**Onde:** `docs/marketing/01-COPY-PAGINA.md`, nas três seções da PARTE E. São **6 linhas de tabela**, cada uma com o texto novo já escrito abaixo — substituir a linha inteira, da primeira `|` à última.

**Seção E.2 — Seção 1 · Topo** (era linha 386):
```
| Microlinha do botão | **Padrão (celular/tablet/Mac):** O link de download chega no seu e-mail.<br>**Desktop Windows:** Baixa na hora aqui no PC — e o link vai pro seu e-mail também. |
```

**Seção E.7 — Seção 6 · Como instalar** (era linha 484):
```
| Passo 1 | **Baixe o ZIP** — direto aqui no PC ou pelo link que vai pro seu e-mail. |
```

**Seção E.10 — Seção 9 · Chamada final + e-mail** (eram linhas 524, 526, 528, 530):
```
| Apoio | **Padrão:** Digite seu e-mail e receba o link pra baixar o FlowNC Beta.<br>**Desktop Windows:** Digite seu e-mail: o download começa na hora, e o link ainda vai pro seu e-mail como garantia. |
```
```
| Botão | **Padrão:** Receber o link<br>**Desktop Windows:** Baixar agora |
```
```
| Mensagem pós-envio | **Padrão:** Pronto! O link tá no seu e-mail. Se não chegar em 1 minuto, olhe o spam.<br>**Desktop Windows:** Baixando o FlowNC… o link também foi pro seu e-mail, como garantia. |
```
```
| Erro — falha no envio | **Padrão:** Não foi dessa vez — tente de novo ou escreva pra contato.flownc@gmail.com<br>**Desktop Windows:** O download começou. Só não consegui guardar seu e-mail — se quiser receber o aviso de versão nova, escreva pra contato.flownc@gmail.com. |
```

**Além das 6 linhas**, acrescentar esta nota logo abaixo da tabela da E.10:
```
**Variante "Desktop Windows"** = quando o JS marca `<html class="is-instant-download">`, o que acontece em desktop Windows com mouse (`navigator.userAgent` + `pointer: fine`) — **nunca** por largura de tela. Um iPad largo recebe a variante Padrão. Fonte do comportamento: `assets/lp-v4/js/lp-v4.js` (bloco do formulário) e as regras `.only-email` / `.only-instant` em `assets/lp-v4/css/lp-v4.css`.
```

**Pronto quando:** `grep -c "Baixa na hora aqui no PC\|o download começa na hora\|Baixando o FlowNC\|Baixar agora" docs/marketing/01-COPY-PAGINA.md` retorna 4 ou mais, **e** `grep -c "is-instant-download" docs/marketing/01-COPY-PAGINA.md` retorna 1 ou mais (a nota).

**Se falhar:** sem risco técnico — é só documentação. Se esquecido, não quebra nada em produção, só deixa o contrato desatualizado; retomar em qualquer sessão futura antes de a página mudar de novo.

---

# Ordem de execução e quem faz o quê
As duas frentes são independentes — o código não espera o DNS.

| Bloco | Passos | Quem | Depende de |
|---|---|---|---|
| 1 | A1, A2, A3 — log de erro do Resend + secret | agente | — |
| 2 | B1–B9 — `_redirects`, `lead.js`, form, JS | agente | — |
| 3 | C1–C5 — CSS, copy, contrato | agente | bloco 2 (usa a classe do JS) |
| 4 | D1 — subir servidor local | agente | blocos 1-3 |
| 4 | D2–D5 — testes no navegador | **Mestre** (agente conduz e entrega a URL) | D1 |
| 5 | A4–A8 — domínio no Resend + DNS + DMARC | **Mestre** | — (roda em paralelo) |
| 6 | A9, A10 — `LEAD_FROM` + tamanho no e-mail | agente | A8 confirmado |
| 7 | A11, D6, D7 — conferir vars, deploy, e-mail real | agente, com o Mestre olhando | 4 e 6 |

**Bloqueio único:** o bloco 6 só começa depois do Mestre confirmar "Verified" (A8). Tudo do bloco 1 ao 4 pode ser feito e testado hoje, sem domínio.

**Se um bloco travar:** blocos 1-4 são autossuficientes — travar em qualquer passo do bloco 5 (Mestre/DNS) não impede terminar e testar localmente os blocos 1-4 no mesmo dia. Só o bloco 6 (e por consequência o 7) fica bloqueado esperando A8.

---

# Verificação (fim a fim)

> **Quem executa:** D1, D6 e D7 são do agente (terminal). **D2, D3, D4 e D5 acontecem no navegador — o agente não tem um.** Nesses quatro, o agente entrega ao Mestre a URL local em bloco de código junto do checklist do passo, e o Mestre responde item a item. Só a resposta do Mestre fecha o passo (ver Pré-requisitos §3).

### D1. SUBIR o servidor local
**Onde:** dentro de `docs/site/`, **em background ou num segundo terminal** (o comando não retorna sozinho):
```bash
npx wrangler pages dev .
```
**Pronto quando:** a saída imprime "Compiled Worker successfully" e mostra a URL local (algo como `http://localhost:8788`). Entregar essa URL ao Mestre em bloco de código antes de pedir os testes D2-D5.

**Se falhar:** se o build não compilar, o erro do terminal aponta o arquivo — quase certo que é `lead.js` (A1/B2) ou `wrangler.toml` (A9) mal editados. Voltar ao passo correspondente e comparar com o "por:"/bloco citado antes de tentar de novo. Não seguir para D2 com o servidor local fora do ar.

---

### D2. TESTAR o fluxo desktop (Windows, mouse, largura > 640px) — **Mestre no navegador**
**Ação:** abrir a URL local do D1, ir até a seção `#baixar`, digitar um e-mail válido e clicar no botão.

**Pronto quando, tudo junto:** o botão já estava escrito **"Baixar agora"** antes do clique · o `.zip` começa a baixar **imediatamente** ao clicar, antes da resposta da API · a mensagem exibida é "Baixando o FlowNC… o link também foi pro seu e-mail, como garantia." · o botão vira "Baixando ✓".

**Se falhar:** cada sintoma aponta pra um passo diferente — botão não nasce como "Baixar agora" → revisar B4; download não dispara ou dispara atrasado → revisar B1 (URL) e B6 (posição do `a.click()`); mensagem/rótulo errados → revisar B7/B8. Não seguir para D3 até os 4 itens baterem juntos.

---

### D3. TESTAR o fluxo mobile (DevTools em modo responsivo, ≤640px) — **Mestre no navegador**
**Pronto quando, tudo junto:** **nenhum** download é disparado · o botão está escrito "Receber o link" e vira "Enviado ✓" · a mensagem é a de hoje ("Pronto! O link tá no seu e-mail…").

> Nota: `podeBaixar` lê o `navigator.userAgent`. Para simular mobile de verdade, usar a emulação de dispositivo do DevTools (que troca o user-agent), não só redimensionar a janela.

**Se falhar:** se o download disparar mesmo em modo mobile, o teste provavelmente só redimensionou a janela sem trocar o user-agent (nota acima) — repetir com um dispositivo emulado de verdade antes de considerar isso um bug em B4.

---

### D4. CONFERIR que a copy casa com o comportamento — **Mestre no navegador**
**Pronto quando:** onde o download é imediato, os textos do hero (`index.html:50`) e do card do form (`:324`) mostram a versão "na hora"; onde não é, mostram a versão "e-mail". Nunca as duas ao mesmo tempo, nunca a errada.

**Se falhar:** se as duas variantes aparecerem juntas, ou nenhuma, revisar C1 (a classe `is-instant-download` só existe se B4 rodou certo) antes de mexer no HTML de C2/C3.

---

### D5. TESTAR o caminho de erro — **agente derruba, Mestre testa no navegador**
**Ação (agente):** derrubar a API de propósito renomeando o arquivo da Function, a partir da **raiz do repo**:
```bash
mv docs/site/functions/api/lead.js docs/site/functions/api/lead.js.bak
```
**Ação (Mestre):** repetir o envio de e-mail na página, em desktop Windows.

**Pronto quando:** o download acontece assim mesmo **e** a mensagem exibida é "O download começou. Só não consegui guardar seu e-mail…".

**Restaurar (obrigatório, mesmo se o teste falhar):**
```bash
mv docs/site/functions/api/lead.js.bak docs/site/functions/api/lead.js
```
Depois de restaurar, conferir que o lead do teste anterior (D2) foi gravado, de dentro de `docs/site/`:
```bash
npx wrangler d1 execute flownc_leads --local --command "SELECT * FROM leads"
```

**Se falhar:** se o download **não** acontecer quando a API está fora do ar, é sinal de que B6 ficou depois do `await fetch` (ou dentro do `try`) — revisar B6. **Lembrete obrigatório:** o `mv` de restauração acima roda de qualquer jeito, mesmo com o teste falhando, **antes** de fechar a sessão ou rodar D6 — esquecer isso publica o site sem o endpoint `/api/lead`. Conferir com `ls docs/site/functions/api/` que existe `lead.js` e **não** existe `lead.js.bak`.

---

### D6. [CRÍTICO] PUBLICAR o site
**Onde:** seguir `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`, de dentro de `docs/site/`:
```bash
npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true
```

**Pronto quando:** a saída imprime **"Compiled Worker successfully"** *e* **"Uploading Functions bundle"**. Se faltar qualquer uma, as Functions ficaram de fora → `POST /api/lead` responde 405 e o formulário quebra.

**Duas coisas diferentes chamadas "branch" — não confundir:**
- `--branch master` no comando é o **ambiente do Cloudflare Pages** (`master` = produção). Esse valor é fixo e não muda, independente de onde o git estiver.
- A branch **do git** onde as mudanças moram hoje é `preview-melhorias`. O `wrangler pages deploy` publica os **arquivos do disco**, não o que está commitado — então rodar o comando com a working tree em `preview-melhorias` publica exatamente o que foi editado nesta sessão.
- **Antes de rodar:** confirmar com o Mestre se ele quer publicar direto de `preview-melhorias` ou fazer o merge em `master` primeiro. Essa é decisão dele, não do agente.

**Se falhar:** um deploy do Cloudflare Pages é atômico — se ele falhar ou sair incompleto, a versão anterior **continua no ar** (o site não fica fora do ar por causa disso). Não repetir o deploy às cegas: voltar em D1-D5 (verificação local) até todos os critérios baterem de novo, só então repetir D6. Nunca publicar sem D1-D5 verdes e sem a confirmação de A11.

---

### D7. TESTAR a entrega de e-mail real *(depende de A8 + A9 + D6)*
**Ação:** abrir os logs ao vivo em um terminal —
```bash
npx wrangler pages deployment tail --project-name flownc-site
```
— e cadastrar no site publicado um e-mail externo real (Gmail/Outlook que **não** seja o dono da conta Resend).

**Pronto quando:** o e-mail de boas-vindas com o link chega na caixa do lead (conferir spam) **e** o aviso interno chega no `contato.flownc@gmail.com`. Se o Resend recusar, o log agora diz o motivo (graças a A1).

**Se falhar:** o log do `deployment tail` (graças a A1) mostra o `status` e o corpo da resposta do Resend — usar essa mensagem, não adivinhar. Causas prováveis: domínio ainda não "Verified" de fato (reconferir A8 direto no painel do Resend), `LEAD_FROM` com sintaxe errada (formato precisa ser `Nome <email@dominio>`, igual ao exemplo de A9), ou secret `RESEND_API_KEY` desatualizada.

---

# Notas de regras do projeto
- **Sem bump de versão:** as mudanças tocam `docs/site/`, não `flownc/` nem o contrato visual `01-PAINEL-CONTRATO-VISUAL.html`.
- Regra "mockup primeiro" vale pra UI do app, não pra este site de vendas (contrato próprio em `docs/marketing/`).
- **Entrega interativa:** ao fim de cada Parte (A, B, C), atualizar `_sessao/entrega.html` e avisar o Mestre pra dar F5, entregando o caminho em bloco de código.
- **Copy da Parte C já aprovada:** aprovar este plano vale como aprovação dos textos de C2, C3 e C4 — não é preciso gate separado antes de editar o `index.html`. Só abrir novo ciclo se o texto mudar em relação ao que está escrito aqui.
