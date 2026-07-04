# Plano de Implementação — Captura de e-mail da página de vendas

> Criado: 2026-07-03 · Status: **a implementar** (só descrição; nada foi codado ainda).
> Objetivo: fazer o e-mail que o visitante digita antes de baixar o FlowNC **realmente ser salvo** e chegar ao Mestre, em vez de ser descartado como hoje.
> Alinhado com: `PLANO-BETA-TESTADORES.md` (e-mail antes do download = SIM, via Cloudflare D1) e `PLANO-PAINEL-ADMIN.md` (§3 arquitetura de dados, §4 regras). Este documento é a parte que **falta** desses planos: ligar o formulário ao backend.

## 1. Situação atual (o que está configurado hoje)

Verificado em 2026-07-03:

- **Desktop** (`site/index.html` → `site/js/script.js`, form `#betaForm`): valida o formato do e-mail no navegador e, se válido, chama `window.location.href = DOWNLOAD_URL` (ZIP no GitHub). **O e-mail é jogado fora.**
- **Mobile** (`site/mobile.html`, `<script>` inline, form `#mobileEmailForm`): mesma coisa — valida e mostra o link do ZIP na tela. **O e-mail é jogado fora.**
- **Nenhum backend existe**: não há Pages Function, não há banco D1, não há `fetch()` para nenhum endpoint. Não há lista de e-mails, não há reenvio para o Gmail do Mestre.
- A página de privacidade (`site/privacidade.html`, item 5) **já afirma** que o e-mail fica em "Cloudflare D1/KV". Ou seja: hoje a página promete algo que não acontece — corrigir isso é parte do escopo.

Conclusão: a captura **não está pronta**. Este plano descreve o que construir.

## 2. Resultado esperado (definição de pronto)

1. Visitante digita o e-mail e baixa → o e-mail fica gravado num banco.
2. O Mestre consegue ver/exportar essa lista (via export CSV; painel completo vem depois em `PLANO-PAINEL-ADMIN.md`).
3. Opcional recomendado: uma cópia do lead chega no Gmail do Mestre (`contato.flownc@gmail.com`) para ele não depender de abrir o painel.
4. Custo zero (plano gratuito do Cloudflare, decisão já fechada).
5. Download **nunca deixa de funcionar** — se o backend falhar, o download acontece mesmo assim (a coleta não pode travar a conversão).

## 3. Arquitetura escolhida (já decidida nos planos)

Cloudflare Pages + Pages Functions + D1 (SQLite gerenciado, gratuito). Mesma base do `PLANO-PAINEL-ADMIN.md` §3, então o painel futuro lê o mesmo banco sem retrabalho.

```
Formulário (index.html / mobile.html)
   └─ fetch POST /api/lead  { email, versao, origem }
          │
          ▼
   Pages Function  functions/api/lead.js
          │  (valida, normaliza, upsert)
          ▼
   Cloudflare D1  →  tabela leads(id, email, versao, origem, criado_em, status)
          │
          └─ (opcional) dispara e-mail de aviso ao Gmail do Mestre
```

## 4. Passo a passo de implementação

### Passo 1 — Banco D1
- Criar um banco D1 no painel Cloudflare (ex.: `flownc_leads`).
- Criar a tabela conforme `PLANO-PAINEL-ADMIN.md` §3:
  ```sql
  CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    versao TEXT,           -- A/B/C (origem do teste, se houver)
    origem TEXT,           -- 'desktop' | 'mobile'
    criado_em TEXT NOT NULL,
    status TEXT DEFAULT 'novo'
  );
  ```
- No projeto Cloudflare Pages, vincular o D1 com o binding `DB` (Settings → Functions → D1 bindings).

### Passo 2 — Pages Function `POST /api/lead`
- Criar `site/functions/api/lead.js` (estrutura de Pages Functions: a pasta `functions/` vira rota automática).
- Lógica:
  1. Aceitar só `POST` com JSON `{ email, versao?, origem? }`.
  2. Validar/normalizar o e-mail (minúsculo, `trim`, regex simples).
  3. `INSERT ... ON CONFLICT(email) DO NOTHING` (upsert — duplicado não conta duas vezes, regra do §4.2 do plano do painel).
  4. Responder `200 {ok:true}` sempre que válido; `400` se e-mail inválido.
  5. Nunca devolver erro que trave o front — o front baixa mesmo se der 500.
- CORS: como a função e a página vivem no mesmo domínio Cloudflare Pages, não precisa CORS. Se hospedar em domínio diferente, adicionar cabeçalhos.

### Passo 3 — Ligar os formulários ao endpoint
- **Desktop** — em `site/js/script.js`, no handler do `#betaForm`, antes do `setTimeout` do download, chamar:
  ```js
  fetch('/api/lead', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: emailVal, origem: 'desktop' })
  }).catch(() => {}); // falha silenciosa — download continua
  ```
- **Mobile** — mesmo `fetch` no `<script>` inline do `#mobileEmailForm`, com `origem: 'mobile'`.
- **Regra de ouro:** o `fetch` é "dispara e esquece" (`.catch` vazio). O download **não pode** depender da resposta. A experiência do usuário fica idêntica à de hoje; só passa a gravar o e-mail por trás.
- Se/quando existir teste A/B/C, ler a `versao` da URL e mandar junto (§4.5 do plano do painel).

### Passo 4 — (Opcional recomendado) aviso no Gmail do Mestre
- Dentro da `lead.js`, após gravar, disparar um e-mail para `contato.flownc@gmail.com` com o lead novo.
- Cloudflare Functions não manda e-mail sozinho; usar um serviço gratuito de envio via API (ex.: Resend/MailChannels) com uma chave guardada como variável de ambiente (secret) no Pages. Detalhe de qual serviço = decisão técnica na hora de implementar.
- Se o Mestre preferir simplicidade agora, **pular o Passo 4** e conferir os leads pelo export CSV/painel — a coleta no D1 já resolve o essencial.

### Passo 5 — Alinhar a página de privacidade
- Confirmar que o texto do item 5 de `site/privacidade.html` bate com o que foi implementado (D1, acesso só do Mestre). Ajustar a redação se o Passo 4 (envio ao Gmail) entrar, para citar o uso do e-mail.

### Passo 6 — Teste ponta a ponta
1. Publicar no Cloudflare Pages (com o binding D1 ativo).
2. Enviar um e-mail de teste pelo desktop e outro pelo mobile.
3. Conferir no D1 (console do Cloudflare) que os dois registros entraram, com `origem` certa e sem duplicar ao reenviar o mesmo e-mail.
4. Confirmar que, com o backend fora do ar (simular erro), o **download ainda acontece**.

## 5. Fora de escopo deste plano
- Painel administrativo visual (leads, gráficos) → `PLANO-PAINEL-ADMIN.md` (v2 em diante).
- Registro de eventos de visita/demo/download → mesmo plano do painel §4; pode entrar junto no `lead.js`/`evento.js`, mas não é obrigatório para "capturar o e-mail".
- Trava de expiração do beta no app → `PLANO-BETA-TESTADORES.md` Etapa 1.

## 6. Dependências / o que o Mestre precisa decidir
- Conta Cloudflare com o site já publicado em Pages (ou publicar agora).
- Decidir se entra o **Passo 4** (aviso no Gmail) já na v1 ou depois.
- Gmail `contato.flownc@gmail.com` criado (já em andamento pelo Mestre).
