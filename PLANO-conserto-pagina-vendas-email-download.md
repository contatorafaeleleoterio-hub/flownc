# Plano — Consertar página de vendas: e-mail não chega + download instantâneo no desktop

## Contexto
A página de vendas do FlowNC (`docs/site/`, Cloudflare Pages + Functions + D1) tem dois problemas:

1. **E-mail com o link não chega ao lead.** O próprio código explica a causa (`functions/api/lead.js:53-56`): enquanto o remetente do Resend for o padrão `onboarding@resend.dev` (sem domínio verificado), **o Resend só entrega e-mail para o dono da conta**. O e-mail interno (aviso ao Mestre) chega; o de boas-vindas com o link pro lead **não sai**. Correção real = domínio verificado no Resend + variável `LEAD_FROM`.

2. **Desktop não baixa nada na hora.** Hoje o fluxo é igual pra desktop e celular: manda o e-mail e mostra "o link tá no seu e-mail" (`assets/lp-v4/js/lp-v4.js:172`). O pedido: no **desktop Windows**, ao digitar o e-mail e clicar, o download começa **na hora**, o botão vira **"Baixar agora"**, e o link **também** vai por e-mail (garantia). No **celular/tablet/Mac**, tudo continua como está (link só por e-mail).

**Decisões do Mestre:** tem domínio pra verificar no Resend · copy do botão desktop = "Baixar agora".

Arquivos ativos do site: `index.html` (form em `#baixar`), `assets/lp-v4/js/lp-v4.js` (JS real), `assets/lp-v4/css/lp-v4.css`, `functions/api/lead.js` (backend), `wrangler.toml`. **Não editar** (cópias/código morto): `js/main.js`, `js/mobile.js`, `js/script.js`, e as pastas `_refino/` (cópia completa do index+css!), `v2/`, `v3/`, `_paginas-arquivadas/`. `mobile.html` é só redirect.

**Fato confirmado:** o release `v4.0.1-beta` existe e tem o asset `FlowNC-Beta-4.0.1.zip` (224.169.874 bytes ≈ **214 MiB**) — o link não está quebrado.

**Auditoria (2026-07-29):** plano revisado por um segundo agente e depois auditado ponto a ponto no código real (`lead.js`, `lp-v4.js`, `lp-v4.css`, `index.html`, `wrangler.toml`, doc oficial da Cloudflare, `gh release view`). Todas as afirmações da revisão se confirmaram no código; os únicos ajustes feitos por causa da auditoria foram: comentário do `target="_blank"` corrigido (B2), citação da doc da Cloudflare anexada (B0), nota de MiB/MB explicada (A3), e duas ambiguidades de execução resolvidas por escrito (quem confirma "Verified" no Resend, e que a aprovação deste plano já cobre a copy da Parte C). Nenhum defeito novo encontrado. **Plano pronto pra execução direta, sem perguntas pendentes.**

---

## Parte A — E-mail passa a chegar de verdade

### A0. Enxergar a falha antes de mexer em DNS (obrigatório, primeiro)
Hoje o backend é **cego**: `enviar()` (`lead.js:64-72`) devolve a resposta do `fetch` e **ninguém checa `res.ok`**. O Resend recusa com **403 + JSON** — isso não lança exceção, então os `catch` de `lead.js:102` e `lead.js:114` **nunca disparam** e nada vai pro log. Sem corrigir isso, todo teste de entrega vira adivinhação.

- Em `lead.js`, fazer `enviar()` checar a resposta e logar o corpo do erro:
  ```js
  const enviar = async (payload) => {
    const res = await fetch('https://api.resend.com/emails', { /* ...igual... */ });
    if (!res.ok) console.error('lead: Resend recusou', res.status, await res.text());
    return res;
  };
  ```
- Conferir se a chave existe: `npx wrangler pages secret list --project-name flownc-site` (rodar dentro de `docs/site/`). Se `RESEND_API_KEY` não aparecer, nem o aviso interno saía → `npx wrangler pages secret put RESEND_API_KEY --project-name flownc-site`.
- Ler os logs ao vivo durante o teste: `npx wrangler pages deployment tail --project-name flownc-site`.

### A1. Verificar o domínio `flownc.com.br` no Resend
Painel do Resend → "Domains" → adicionar **`flownc.com.br`** → aplicar no DNS os registros gerados (SPF/`MX`, DKIM) → aguardar o status "Verified".

- **Onde mexer no DNS:** o `.com.br` é registrado no **registro.br**. Se os nameservers ainda forem os do registro.br, os registros vão lá (Painel → DNS → Editar zona). Se o domínio já estiver na Cloudflare (nameservers `*.ns.cloudflare.com`), vai em Dashboard → DNS → Records. **Conferir isso antes** — é o passo que costuma travar: `nslookup -type=ns flownc.com.br`.
- **DMARC não é opcional** na prática: o Gmail exige política DMARC pra remetente novo. Publicar junto: `_dmarc.flownc.com.br` TXT → `v=DMARC1; p=none; rua=mailto:contato.flownc@gmail.com`.
- Fora deste escopo (não fazer agora): apontar o **site** pro `flownc.com.br`. Aqui o domínio serve só pra assinar o e-mail; a página continua em `flownc-site.pages.dev`.

### A2. Definir o remetente `LEAD_FROM`
Em `docs/site/wrangler.toml`, no bloco `[vars]` já existente:
```toml
[vars]
LEAD_NOTIFY_TO = "contato.flownc@gmail.com"
LEAD_FROM = "FlowNC <contato@flownc.com.br>"
```
O `reply_to` continua sendo o Gmail (`lead.js:59`) — quem responder o e-mail cai direto no Mestre, sem precisar de caixa postal no domínio novo.
`lead.js:58` já lê `env.LEAD_FROM` — nenhuma mudança extra ali.

⚠️ **Atenção:** com `pages_build_output_dir` no `wrangler.toml`, o arquivo vira a fonte de verdade e as variáveis definidas **no dashboard da Cloudflare são ignoradas/sobrescritas** no deploy. Antes de subir, conferir no painel se existe alguma var setada por lá que sumiria (secrets não são afetados).

### A3. Corrigir o tamanho no corpo do e-mail
`lead.js:88` diz "~211 MB"; o arquivo tem 224.169.874 bytes = ~214 MiB (cálculo binário — é o que o Explorer do Windows mostra nas propriedades do arquivo) ou ~224 MB decimais. Ajustar pra "~214 MB" (bate com o que o usuário Windows vai ver ao checar o arquivo).

### A4. Teste de entrega
Após o deploy: cadastrar um e-mail externo real (Gmail/Outlook que **não** seja o dono da conta Resend), com o `deployment tail` aberto. Confirmar o e-mail de boas-vindas com o link (olhar spam) e o aviso interno. Se o Resend recusar, agora o log diz o motivo.

---

## Parte B — Download instantâneo no desktop Windows

### B0. Fonte única da URL (`docs/site/_redirects` — arquivo novo, 1 linha)
Evita as duas/três cópias da URL do release. Confirmado na doc oficial da Cloudflare (developers.cloudflare.com/pages/configuration/redirects/): redirects estáticos (301/302/307/308) aceitam destino externo — só o modo "Proxying" (200) é restrito a URL relativa do próprio site. Criar `docs/site/_redirects`:
```
/baixar.zip 302 https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip
```
- Front usa `/baixar.zip`; e-mail usa `https://flownc-site.pages.dev/baixar.zip`.
- Quando sair release nova, **muda 1 linha só**.
- Em `lead.js`, trocar o `DOWNLOAD_URL` (`lead.js:60-62`) por essa URL curta **e tirá-lo de dentro do `if (env.RESEND_API_KEY)`** — hoje, sem a chave, a URL não existe em lugar nenhum do backend.

### B1. `docs/site/index.html` (seção `#baixar`, linhas 325-330)
- Adicionar no `<form data-lead-form>`: `data-download-url="/baixar.zip"`.
- Manter o `data-submit-label="Receber o link"` do botão (`index.html:329`) — o JS troca pra "Baixar agora" só quando for desktop Windows (evita "flash" errado no celular).

### B2. `docs/site/assets/lp-v4/js/lp-v4.js` (bloco do form, linhas 118-194)

**Critério de "quem baixa na hora" — plataforma, não largura.** O FlowNC é `.exe` de Windows: um iPad em 1024px de largura passaria no teste `max-width: 700px` e baixaria 214 MB de um programa que não roda. Largura decide layout, não capacidade.
```js
const podeBaixar = /Windows/i.test(navigator.userAgent)
  && window.matchMedia("(pointer: fine)").matches;
const downloadUrl = form.dataset.downloadUrl || "";
```
- Se `podeBaixar && downloadUrl`: trocar o rótulo do botão pra **"Baixar agora"** (e usar esse valor como `defaultLabel`) **e** marcar o documento — `document.documentElement.classList.add("is-instant-download")`. É essa classe que a Parte C usa pra trocar a copy, garantindo que **texto e comportamento nunca discordem** (um Mac em tela grande não pode ler "baixa na hora" e receber só e-mail).
- **Corrigir de passagem** o `origem` do payload (`lp-v4.js:162`): usa `max-width: 700px`, mas a troca de botão mobile/desktop no CSS é em `max-width: 640px` (`lp-v4.css:1124,1162-1163`). Entre 641px e 700px o usuário vê o botão desktop e o backend grava "mobile". Alinhar o JS em **640px**.

**Disparo do download — síncrono, dentro do gesto do clique.** Chamar `<a>.click()` *depois* do `await fetch` sai da janela de ativação do usuário (o Safari bloqueia; o Chrome tolera só o primeiro). Então, no `submit`, logo após validar o e-mail e **antes** do `await`:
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
Só depois monta o payload e dispara o POST — ou seja, quando o clique acontece, o POST ainda nem começou (não há "requisição em voo" pra proteger; o `target="_blank"` existe pra não perder esta aba, não pra proteger o fetch). O download e o cadastro passam a ser independentes — que é o objetivo ("nunca travar a conversão").

**Mensagens (ramo desktop x mobile):**
- Sucesso, desktop: *"Baixando o FlowNC… o link também foi pro seu e-mail, como garantia."* Botão → "Baixando ✓".
- Sucesso, mobile: manter exatamente o de hoje (`lp-v4.js:172` + botão "Enviado ✓").
- **Erro (`lp-v4.js:184-192`) — bifurcar também.** Hoje o `catch` mostra "Não foi dessa vez", o que contradiz o download que já está rolando no desktop. No desktop, mensagem própria: *"O download começou. Só não consegui guardar seu e-mail — se quiser receber o aviso de versão nova, escreva pra contato.flownc@gmail.com."* No mobile, manter o texto atual.

---

## Parte C — Copy: sincronizar página e contrato de marketing
Com download na hora, três textos passam a mentir pra metade do público. Copy **já decidida** — aplicar no `index.html` e registrar em `docs/marketing/01-COPY-PAGINA.md` (todo texto no ar mora lá), junto do botão "Baixar agora" e das mensagens de sucesso/erro da Parte B.

**Mecanismo (4 linhas no `lp-v4.css`)** — troca guiada pela classe que o JS põe no `<html>`, não pela largura da tela:
```css
.only-instant { display: none; }
html.is-instant-download .only-instant { display: inline; }
html.is-instant-download .only-email { display: none; }
```

| Onde | Texto novo |
|---|---|
| `index.html:50` (`.cta-note` do hero) | `<span class="only-email">O link de download chega no seu e-mail.</span><span class="only-instant">Baixa na hora aqui no PC — e o link vai pro seu e-mail também.</span>` |
| `index.html:324` (card do form) | `<span class="only-email">Digite seu e-mail e receba o link pra baixar o FlowNC Beta.</span><span class="only-instant">Digite seu e-mail: o download começa na hora, e o link ainda vai pro seu e-mail como garantia.</span>` |
| `index.html:241` (passo a passo) | "Baixe o ZIP — direto aqui no PC ou pelo link que vai pro seu e-mail." (frase única, serve aos dois — sem `<span>`) |

Sticky CTA (`index.html:358`) e CTAs do hero (`index.html:48-49,89-90`) são âncoras pro `#baixar` — **não mudam**.

---

---

## Ordem de execução e quem faz o quê
As duas frentes são independentes — o código não espera o DNS.

| # | Passo | Quem | Depende de |
|---|---|---|---|
| 1 | A0 — log de erro do Resend + conferir a secret | agente | — |
| 2 | B0, B1, B2 — `_redirects`, form, JS | agente | — |
| 3 | C — copy + 4 linhas de CSS | agente | 2 (usa a classe do JS) |
| 4 | Verificação local (`pages dev`) | agente | 1-3 |
| 5 | A1 — `flownc.com.br` no Resend + DNS + DMARC | **Mestre** | — (pode rodar em paralelo) |
| 6 | A2, A3 — `LEAD_FROM` + tamanho no e-mail | agente | 5 verificado |
| 7 | Deploy + teste de e-mail real | agente, com o Mestre olhando | 4 e 6 |

**Bloqueio único:** o passo 6 só fecha depois do Resend marcar "Verified" (passo 5). Tudo do 1 ao 4 pode ser feito e testado hoje, sem domínio. **Como confirmar "Verified":** o painel do Resend é acesso exclusivo do Mestre — o agente não tem como checar sozinho. Perguntar direto ao Mestre nesta sessão futura antes de fechar o passo 6; nunca presumir verificado sem essa confirmação explícita.

## Verificação (fim a fim)
1. **Local:** dentro de `docs/site/`, `npx wrangler pages dev .`
   - Windows + mouse, largura > 640px: digitar e-mail → o `.zip` começa a baixar **imediatamente** ao clicar (antes da resposta da API) + mensagem de garantia; botão "Baixar agora".
   - DevTools em modo responsivo (≤640px): só a mensagem "o link tá no seu e-mail"; botão "Receber o link" → "Enviado ✓". Sem download.
   - **Copy casada com o comportamento:** onde o download é imediato, os textos de `index.html:50` e `:324` mostram a versão "na hora"; onde não é, mostram a versão "e-mail". Nunca os dois, nunca o texto errado.
   - **Teste do erro:** derrubar a API (ex.: renomear a rota) e conferir que no desktop o download acontece assim mesmo e a mensagem de erro é a nova.
   - Lead gravado: `npx wrangler d1 execute flownc_leads --local --command "SELECT * FROM leads"`.
2. **E-mail real** (pós domínio verificado + deploy): e-mail externo real, com `deployment tail` aberto; confirmar boas-vindas (checar spam) e aviso interno.
3. **Deploy** — seguir `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`, de dentro de `docs/site/`:
   ```bash
   npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true
   ```
   **Critério de sucesso:** a saída precisa imprimir "Compiled Worker successfully" **e** "Uploading Functions bundle". Se não imprimir, as Functions ficaram de fora → `POST /api/lead` dá 405 e o formulário quebra.
   (As mudanças estão na branch `preview-melhorias`; alinhar merge/deploy com o Mestre.)

## Notas de regras do projeto
- **Sem bump de versão:** as mudanças tocam `docs/site/`, não `flownc/` nem o contrato visual `01-PAINEL-CONTRATO-VISUAL.html`.
- Regra "mockup primeiro" vale pra UI do app, não pra este site de vendas (contrato próprio em `docs/marketing/`).
- **Entrega interativa:** ao fim de cada parte (A, B, C), atualizar `_sessao/entrega.html` e avisar o Mestre pra dar F5, entregando o caminho em bloco de código.
- Toda mudança de copy passa por: contrato (`docs/marketing/01-COPY-PAGINA.md`) → aprovação do Mestre → aplicar no `index.html`. **Já cumprido pra Parte C:** os textos da tabela (linhas 118-123) são finais e foram aprovados junto com este plano — aprovar este plano já vale como aprovação da copy; não é preciso um gate separado antes de editar o `index.html`. Só abrir novo ciclo de aprovação se o texto mudar em relação ao que está escrito aqui.
