# Plano — Verificar domínio no Resend + DNS + deploy (via API, sem navegador)

```
status: pronto para revisão
depende_de: PLANO-conserto-pagina-vendas-email-download.md (blocos 1-4 CONCLUÍDOS e validados pelo Mestre em 2026-07-29)
```

## Contexto
O plano original (`PLANO-conserto-pagina-vendas-email-download.md`, raiz) já teve os blocos 1-4 concluídos e validados pelo Mestre: o download instantâneo no desktop funciona, a copy está sincronizada, e o backend (`lead.js`) já loga quando o Resend recusa um envio.

O que falta é só a Parte A do plano original (e-mail passar a sair de verdade): o domínio `flownc.com.br` precisa ser verificado no Resend (SPF + DKIM + DMARC no DNS) para o Resend parar de restringir a entrega só ao dono da conta.

Achados já confirmados na sessão anterior (passos A2/A4 do plano original, rodados por terminal em 2026-07-29):
- `RESEND_API_KEY` **não existe** ainda como secret do projeto `flownc-site`.
- O domínio já está com nameservers **Cloudflare** (`odin.ns.cloudflare.com` / `fatima.ns.cloudflare.com`) — mesmo tendo sido **comprado no registro.br**, a zona DNS quem gerencia é o Cloudflare (registro.br é só o registrador; a zona ativa está delegada). Isso é comum e não muda o plano: os registros TXT (SPF/DKIM/DMARC) entram via **API do Cloudflare**, não no painel do registro.br.

Motivação da mudança de abordagem: o Mestre pediu para executar os passos A5-A11 (que o plano original marcava como "Mestre", por exigirem clicar em painel) via API/terminal — elimina a espera por ele estar na frente do PC clicando em telas.

**Limite real que não desaparece:** o agente que executar este plano precisa confirmar se tem ferramenta de navegador. Se não tiver (só Bash/PowerShell/arquivos, como na sessão que escreveu este plano), tudo abaixo é 100% API/CLI — nenhum "clique" simulado, e o passo 8 (A11) fica como pendência exclusiva do Mestre.

## Credenciais necessárias (o Mestre fornece, o agente não pode gerar)
1. **Resend API Key** — painel Resend → API Keys → Create (permissão padrão "Full access" serve; é a mesma chave que depois vira o secret `RESEND_API_KEY` do Cloudflare Pages).
2. **Cloudflare API Token** — dash.cloudflare.com → My Profile → API Tokens → Create Token → template "Edit zone DNS", escopo restrito à zona `flownc.com.br`. Precisa ser criado **na mesma conta Cloudflare que hospeda o Pages `flownc-site`** (é a que já responde pelos nameservers achados no A4).

Nota de segurança: colar essas chaves no chat as expõe no histórico da sessão. Path mais seguro se o Mestre preferir: ele mesmo roda só o comando do secret (`wrangler pages secret put`, que não ecoa no terminal) e passa ao agente apenas o Cloudflare API Token (usado via `curl`, nunca salvo em arquivo).

## Passo a passo

### 1. Descobrir o zone_id do Cloudflare
```bash
curl -s -H "Authorization: Bearer $CF_TOKEN" "https://api.cloudflare.com/client/v4/zones?name=flownc.com.br"
```
Pronto quando: resposta `success: true` com 1 zona e o `id` capturado.
Se falhar: token sem escopo pra listar zonas ou zona não está nessa conta — confirmar com o Mestre em qual conta Cloudflare a zona foi criada.

### 2. Criar o domínio no Resend
```bash
curl -s -X POST https://api.resend.com/domains \
  -H "Authorization: Bearer $RESEND_KEY" -H "Content-Type: application/json" \
  -d '{"name":"flownc.com.br"}'
```
Pronto quando: resposta traz `id` do domínio e a lista `records` (SPF via MX/TXT + DKIM via TXT/CNAME, conforme a região).
Se falhar: domínio já cadastrado em outra conta Resend → não recriar, confirmar com o Mestre.

### 3. Publicar os registros retornados pelo Resend na zona Cloudflare
Para cada item de `records` do passo 2:
```bash
curl -s -X POST "https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records" \
  -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"<tipo>","name":"<nome>","content":"<valor>","ttl":3600}'
```
Pronto quando: cada chamada retorna `success: true` e um `id` de registro novo.
Se falhar (registro duplicado/conflito): checar se já existe um registro igual antes de tentar de novo — não duplicar.

### 4. Publicar o registro DMARC (não vem do Resend, é fixo)
```bash
curl -s -X POST "https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records" \
  -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" \
  -d '{"type":"TXT","name":"_dmarc.flownc.com.br","content":"v=DMARC1; p=none; rua=mailto:contato.flownc@gmail.com","ttl":3600}'
```
Pronto quando: `success: true`.

### 5. Forçar/checar verificação no Resend até "verified"
```bash
curl -s -X POST https://api.resend.com/domains/$DOMAIN_ID/verify -H "Authorization: Bearer $RESEND_KEY"
curl -s https://api.resend.com/domains/$DOMAIN_ID -H "Authorization: Bearer $RESEND_KEY"
```
Pronto quando: `status` retorna `"verified"`.
Se falhar: propagação de DNS pode levar minutos a até 24h — repetir o GET periodicamente (não em loop apertado); se passar de 24h sem verificar, comparar os registros publicados byte a byte com os pedidos pelo Resend.

### 6. Setar o secret `RESEND_API_KEY` no Cloudflare Pages (não-interativo)
Rodar de dentro de `docs/site`:
```bash
printf '%s' "$RESEND_KEY" | npx wrangler pages secret put RESEND_API_KEY --project-name flownc-site
```
Pronto quando: `npx wrangler pages secret list --project-name flownc-site` passa a listar `RESEND_API_KEY`.

### 7. Ativar `LEAD_FROM` no `wrangler.toml` (passo A9 do plano original)
Arquivo: `docs/site/wrangler.toml`, bloco `[vars]` (linhas 19-23 no estado atual). Trocar o comentário por uma linha ativa:
```toml
[vars]
LEAD_NOTIFY_TO = "contato.flownc@gmail.com"
LEAD_FROM = "FlowNC <contato@flownc.com.br>"
```
Pronto quando: `grep -n "^LEAD_FROM" docs/site/wrangler.toml` retorna 1 linha sem `#`.
Se falhar: `wrangler.toml` malformado trava qualquer `wrangler pages dev/deploy` — rodar `npx wrangler pages dev .` depois e conferir que sobe sem erro antes de seguir.

### 8. Único passo que continua exigindo o Mestre olhar uma tela (A11 do plano original)
Conferir no Cloudflare Dashboard → Workers & Pages → `flownc-site` → Settings → Environment variables que não há nenhuma var setada só por lá (fora do `wrangler.toml`) — porque `pages_build_output_dir` faz o arquivo local sobrescrever o dashboard no deploy. Não tem equivalente de API confiável pra isso sem risco de não enxergar algo que só aparece na tela.

### 9. Decisão de branch antes do deploy
O comando de deploy usa sempre `--branch master` (ambiente de produção do Pages, fixo). A branch **git** onde as edições estão hoje é `preview-melhorias`. `wrangler pages deploy` publica os arquivos do disco, não o commit — então rodar de dentro de `preview-melhorias` publica exatamente o que já foi testado. **Recomendação:** publicar direto, sem merge prévio pra `master` — evita atraso e o merge pode ser feito depois, com calma. Só perguntar ao Mestre se ele discordar disso.

### 10. Deploy (D6 do plano original)
Dentro de `docs/site`:
```bash
npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true
```
Pronto quando: saída mostra "Compiled Worker successfully" **e** "Uploading Functions bundle".
Se falhar: deploy do Pages é atômico — versão anterior continua no ar. Não repetir às cegas; voltar e conferir os passos 6-7 antes de tentar de novo.

### 11. Teste de e-mail real (D7 do plano original)
```bash
npx wrangler pages deployment tail --project-name flownc-site
```
Cadastrar um e-mail externo real (não o dono da conta Resend) no site publicado e conferir: e-mail de boas-vindas chega ao lead (e ao spam) **e** aviso interno chega em `contato.flownc@gmail.com`.
Se falhar: o log (graças ao A1 já aplicado) mostra o motivo exato da recusa do Resend — usar a mensagem, não adivinhar.

## Verificação end-to-end
- Passo 5 confirma o domínio verificado antes de qualquer coisa depender disso.
- Passo 7 + `wrangler pages dev` local confirmam que o TOML não quebrou nada antes do deploy.
- Passo 11 é o teste real: e-mail chegando de fato fecha o plano inteiro (Parte A + Parte B já validada).

## Riscos e limites assumidos
- Token/chave do Mestre ficam visíveis no histórico da sessão que os usar — aceitável pra uso local do Claude Code, mas o Mestre pode gerar um token com escopo mínimo (só a zona) e revogar depois de usado, se preferir.
- Propagação de DNS (passo 5) não é instantânea — o plano segue em paralelo até lá, sem travar a sessão esperando.
- Passo 8 (A11) é o único que não tem substituto por API — fica pendente até o Mestre confirmar em 1 frase.
- Este plano **não foi revisado por um segundo agente nem auditado no código** (diferente do plano original, que passou por disambiguate → atomize → resilience → validate). Antes de executar, rodar uma revisão cética primeiro — ver prompt de revisão no HANDOFF.md desta sessão.
