# ref/flownc.md — Ficha do produto (inputs pré-preenchidos)

Preenchimento fixo da FASE 1 do `PROTOCOLO.md`. Cada linha: valor resumido + fonte canônica a
consultar para o texto exato. Não copiar copy dos contratos para cá — só apontar.

| # | Campo | Valor FlowNC | Fonte canônica |
|---|-------|--------------|----------------|
| 1 | Produto + categoria | FlowNC — **Editor CNC** desktop Windows; app local, .exe portátil (ZIP), funciona offline. Nunca descrever como SaaS/plataforma/web | `docs/_canonico/02-CONTEXTO-FLOWNC.md`, `08-DECISOES.md` #16 |
| 2 | Proposta de valor + diferencial | Diferencial = **edição em lote** de G-code (a mesma troca em N programas de uma vez) com segurança (backup automático, conferir antes de publicar). H1 e copy vigentes estão CONGELADOS. Hierarquia de propósito (abordagem disponível, não regra) em `02-CONTEXTO-FLOWNC.md` §1.1 | `docs/marketing/01-COPY-PAGINA.md` + `02-CONGELAMENTO-COPY-D.md` |
| 3 | Ação-alvo + microconversões | Macro: **baixar o beta grátis** (e-mail obrigatório antes do download — captura via Cloudflare D1). Micro: assistir demo/animação, ler guia SmartScreen, rolar até preço/FAQ | `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md`, `PLANO-CAPTURA-EMAIL.md`, `docs/site/wrangler.toml` |
| 4 | Persona primária | Programador/operador CNC BR e dono de oficina de usinagem pequena/média. Fala G-code (G54/G55, T01, offsets, "programas"), não fala corporativês. Decide sozinho, desconfiado de software novo, medo de corromper programa | `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` |
| 5 | Personas secundárias / comitê | Não há comitê de compra. No máximo dono ↔ programador na mesma oficina. Seções de "decisor corporativo" não se aplicam | `04-PESQUISA-PAGINA-VENDAS.md` |
| 6 | Provas reais | **NENHUMA disponível** (pré-lançamento: sem logos, depoimentos, cases, números de uso). Substitutos legítimos: demo real do app (vídeo/animação), garantia técnica verificável (backup automático antes de publicar), transparência do beta (grátis, expira 01/09/2026). Coleta de depoimentos de beta-testers = lacuna futura | estado do projeto (ver bloco "Prova social" em `ref/secoes.md`) |
| 7 | Tom / marca / restrições | PT-BR direto de oficina, sem jargão de marketing; explicar termo técnico só quando a persona não usaria. Visual: IBM Plex, azul marca `#2E6BE6`, laranja ação `#E85D04` — tokens no DS da página | `docs/marketing/02-DS-PAGINA.md` (+ `.html`), `VOZ-E-ESTRUTURA.md` |
| 8 | Canal de tráfego | Orgânico + direto (sem tráfego pago hoje). Referência GEO/AI SEO disponível para meta/estrutura | dossiê GEO em `docs/marketing/` |
| 9 | Ticket + complexidade | Hoje: beta gratuito (ticket zero, decisão individual, ciclo curto). Futuro: freemium + assinatura + perpétua — não prometer preço na página sem contrato | `docs/marketing/PRECIFICACAO.md` |

## Objeções reais da persona

1. SmartScreen / "Windows bloqueou" → guia visual já existe no site.
2. Medo de corromper o programa → backup automático + Conferir antes de Publicar.
3. "Funciona com meu controle/dialeto?" → citar Fanuc etc.
4. "Preciso de internet?" → não, app local.
5. "Vai ficar pago? E meu beta?" → expira 01/09/2026, transparência.
6. "O .exe não abre" → extrair o ZIP antes.
