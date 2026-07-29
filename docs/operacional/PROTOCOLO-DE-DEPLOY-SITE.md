# PROTOCOLO — Publicar o site (página de vendas) e verificar leads
> Gatilho: o Mestre diz **"subir o site"**, **"publicar a página"**, **"colocar no ar"**, **"deploy do site"** ou pede para verificar/ver os **leads**.
> Objetivo: publicar o `docs/site/` em produção sem cair nas armadilhas do Cloudflare Pages e saber conferir os cadastros.

---

## 0. Onde o site vive (mapa rápido)
- **Hospedagem:** Cloudflare Pages, projeto **`flownc-site`** → domínio **https://flownc-site.pages.dev**.
- **Código:** pasta `docs/site/` do repo. Desktop = `docs/site/index.html`; mobile = `docs/site/mobile.html`; estilos = `docs/site/style.css`; JS = `docs/site/js/`.
- **Backend (Functions):** `docs/site/functions/api/` — `lead.js` (captura de e-mail) e `bug-report.js`. Rodam como Cloudflare Workers.
- **Banco:** Cloudflare **D1** `flownc_leads` (tabelas `leads` e `bug_reports`). O binding `DB` está declarado em **`docs/site/wrangler.toml`**.
- **Download do app:** NÃO é servido pelo Pages — vem do **GitHub Releases** (ver `PROTOCOLO-DE-BUILD-EXE.md` §7). Sandbox de rascunhos em `docs/site/v2/` **não** é o que está no ar.

---

## 1. ⚠️ As duas armadilhas que quebram o deploy (ler antes de qualquer coisa)

**1) Branch de produção é `master`, NÃO `main`.**
Publicar com `--branch main` gera só um **Preview** (URL tipo `main.flownc-site.pages.dev`) — o domínio principal **não muda**. Produção exige `--branch master`.

**2) Rodar o deploy de DENTRO de `docs/site/`, nunca da raiz do repo.**
O `wrangler.toml` (com o binding do D1 **e** a config das Functions) fica em `docs/site/`. Se rodar `wrangler pages deploy site` da raiz, o Wrangler **não lê esse arquivo** → publica o HTML mas **sem as Functions e sem o banco**. Sintoma: `GET /api/lead` responde **200** (servido como estático) e `POST /api/lead` dá **405** → o formulário de e-mail falha e, como **o download só dispara depois do cadastro (200)**, o download nunca começa. Deploy correto imprime **"Compiled Worker successfully"** + **"Uploading Functions bundle"**; se essas linhas não aparecem, as Functions ficaram de fora.

---

## 2. Passo a passo do deploy (produção)
```
cd docs/site
npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true
```
Conferir na saída as linhas **"Compiled Worker successfully"** e **"Uploading Functions bundle"**.

Regra do projeto: **sem `git push`** (a publicação é o deploy do Cloudflare + o Release, não o Git). Commitar as mudanças de `docs/site/` localmente é opcional/normal, mas não é o que coloca no ar.

## 3. Verificação pós-deploy (obrigatória)
```
curl -s -o /dev/null -w "GET %{http_code}\n"  https://flownc-site.pages.dev/api/lead
curl -s -o /dev/null -w "POST %{http_code}\n" -X POST https://flownc-site.pages.dev/api/lead \
  -H "Content-Type: application/json" -d '{"email":"teste@exemplo.com"}'
```
Esperado: **POST → 200 `{"ok":true}`**. (GET pode ser 405 quando as Functions estão ativas — o handler só aceita POST.) Se POST der 405, o deploy saiu sem Functions → revisar as duas armadilhas do §1.
- Confirmar a headline no ar (`curl -s https://flownc-site.pages.dev | grep -i "<h1"`).
- Cache da CDN pode levar 1–2 min no domínio principal; o alias do deploy (`<hash>.flownc-site.pages.dev`) já mostra na hora.

## 4. Fluxo do download (para entender o "não está funcionando")
**Atualizado 2026-07-29** — a descrição antiga (window.location após POST) valia para `js/script.js`/`js/mobile.js`, hoje código morto. O JS ativo é `docs/site/assets/lp-v4/js/lp-v4.js`: o usuário informa o e-mail → `POST /api/lead` → o front só mostra "o link tá no seu e-mail" (nunca baixa nem redireciona). O `.zip` chega por e-mail via Resend, com a URL pública do Release `v4.0.1-beta/FlowNC-Beta-4.0.1.zip` — sem token, quem tiver o link baixa direto. `PLANO-conserto-pagina-vendas-email-download.md` (raiz do repo) é o plano fechado que conserta o e-mail (Resend sem domínio verificado) e adiciona download instantâneo no desktop Windows.

---

## 5. Verificar os leads capturados
**Console web (visual):** Dashboard Cloudflare → Workers & Pages → D1 → `flownc_leads` → aba **Console** → `SELECT * FROM leads;`. Link direto:
```
https://dash.cloudflare.com/6b8c90369455a504e560d9fac74eea0c/workers/d1/databases/4c6795cf-e0b7-4f14-a719-187be6ab74e5/console
```
**Linha de comando** (de dentro de `docs/site/`, o `--remote` é obrigatório — sem ele consulta um banco local vazio):
```
cd docs/site
npx wrangler d1 execute flownc_leads --remote --command "SELECT * FROM leads ORDER BY id DESC;"
```
Colunas da tabela `leads`: `id, email, nome, versao, origem` (+ carimbo de criação). Apagar um teste: `... --command "DELETE FROM leads WHERE email='teste@exemplo.com';"`.

## 6. Regra de copy (não esquecer)
Todo texto que vai ao ar passa pelo contrato `docs/marketing/01-COPY-PAGINA.md` (propor → Mestre aprova → aplicar em **desktop E mobile**). Proibido editar texto direto no HTML sem passar pelo contrato.

---

## 7. Resumo de uma linha
Deploy de dentro de `docs/site/`, sempre `--branch master`, confirmar "Uploading Functions bundle" e `POST /api/lead → 200`; download é servido pelo GitHub Releases e destravado só após o lead; leads conferidos no D1 `flownc_leads` com `--remote`.
