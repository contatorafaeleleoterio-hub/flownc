# Protocolo — Painel de Gestão FlowNC

## Onde encontrar o token dos agentes

O token Bearer para autenticação de agentes/automações no Painel de Gestão (`/api/estado`) está cadastrado de forma segura como secret de ambiente no Cloudflare Pages:
- **Projeto Cloudflare Pages:** `flownc-painel`
- **Nome do Secret:** `PAINEL_TOKEN_AGENTE`
- **Uso em Requisições:** `Authorization: Bearer <PAINEL_TOKEN_AGENTE>`

> **Nota de Segurança:** Nunca escreva o valor literal do token em arquivos do repositório. Para redefinir ou consultar secrets, utilize o comando `npx wrangler pages secret put PAINEL_TOKEN_AGENTE --project-name flownc-painel`.
