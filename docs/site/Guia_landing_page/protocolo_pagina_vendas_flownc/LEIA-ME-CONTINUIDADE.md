# LEIA-ME-CONTINUIDADE — Especialização do protocolo de página de vendas p/ FlowNC

> Documento de retomada. Lê isto primeiro para continuar de onde parou. Criado ao fim da sessão em que o **Fable 5** fez o trabalho estratégico. Modelo atual da retomada: Opus 4.8.

## Estado atual (o que foi feito nesta sessão)

1. **Cópia criada:** o protocolo genérico foi copiado de `../protocolo_pagina_vendas/` para esta pasta (`protocolo_pagina_vendas_flownc/`). A pasta original permanece **intacta e genérica** — não mexer nela.
2. **Análise estratégica entregue:** `00-MAPEAMENTO-AJUSTES.md` (166 linhas). É o coração do trabalho — o mapa completo de tudo que precisa ser ajustado no protocolo genérico para ficar específico do FlowNC. Já contém todas as decisões tomadas; o agente executor só redige.

**Onde parou:** o mapeamento está pronto e revisado. Nada dos 7 arquivos do protocolo (PROTOCOLO.md + ref/*) foi reescrito ainda — eles ainda estão na versão genérica.

**Próximo passo:** um agente executor (modelo menor) pega o **índice de 13 itens** dentro do `00-MAPEAMENTO-AJUSTES.md` e reescreve os arquivos, item a item, seguindo o detalhamento §A–§K.

## Inventário da pasta

| Arquivo | O que é | Status |
|---|---|---|
| `00-MAPEAMENTO-AJUSTES.md` | **Entregável principal** — decisões vinculantes + índice de 13 itens + detalhamento §A–§K + pendências do Mestre | ✅ Pronto (Fable 5) |
| `LEIA-ME-CONTINUIDADE.md` | Este arquivo — ponto de retomada | ✅ |
| `PROTOCOLO.md` | Núcleo do protocolo, ainda **genérico** (cópia do original) | ⏳ A especializar (itens 2–6) |
| `ref/secoes.md` | Biblioteca de seções, ainda genérica | ⏳ A especializar (item 7) |
| `ref/copywriting.md` | Copy/headlines/CTA, ainda genérico | ⏳ A especializar (item 8) |
| `ref/psicologia.md` | Gatilhos, ainda genérico | ⏳ A ajustar (item 9) |
| `ref/ux.md` | UX/layout, ainda genérico | ⏳ A ajustar (item 10) |
| `ref/qualidade.md` | Checklist, ainda genérico | ⏳ A ajustar (item 11) |
| `ref/flownc.md` | Ficha do produto pré-preenchida | ❌ A CRIAR (item 1) |

## O que o Fable 5 leu para produzir o mapeamento (fontes da análise)

- Protocolo genérico completo: `PROTOCOLO.md` + os 5 `ref/*` + `PLANO_PROTOCOLO.md`.
- `docs/marketing/00-LEIA-ME.md` (papéis dos contratos 01/02/03; fluxo de alteração da página).
- Índice de `docs/marketing/` (contratos, pesquisa, banco de copy, precificação, congelamento da copy D).
- Estrutura de `docs/site/` (confirmado: `index.html` responsivo + `mobile.html` = redirect; `wrangler.toml`; privacidade/termos).
- CLAUDE.md do projeto + memória (categoria "Editor CNC" = decisão #16; app local .exe, não SaaS; beta grátis expira 01/09/2026; sem provas sociais reais hoje; paleta e IBM Plex).

## Como continuar (2 caminhos)

**Caminho A — executar a especialização** (o objetivo final): abrir `00-MAPEAMENTO-AJUSTES.md`, seguir o índice de 13 itens na ordem. Cada item aponta para a seção de detalhamento (§A–§K) com o conteúdo estratégico já decidido. Marcar ~~riscado~~ no índice ao concluir cada um. Ao final, rodar a varredura do item 12 (greps §K + teste de mesa).

**Caminho B — revisar antes de executar:** ler o `00-MAPEAMENTO-AJUSTES.md`, ajustar o que discordar, e só então soltar o executor. Recomendado se você quiser mudar alguma decisão vinculante ou a ordem das seções (§D).

## Pendências que dependem de você (do §final do mapeamento)

1. `docs/marketing/00-LEIA-ME.md` aponta caminhos antigos (`site/` em vez de `docs/site/`) — atualizar é mudança em doc canônico → precisa da sua aprovação.
2. Confirmar o deploy Cloudflare Pages depois da mudança de pasta `site/` → `docs/site/`.
3. Decidir destino final desta pasta: fica em `docs/site/Guia_landing_page/` ou vai pra `docs/operacional/` (onde vivem os protocolos). Recomendado: operacional, por ser específico do FlowNC.
4. Adicionar linha na tabela de gatilhos do `CLAUDE.md` do projeto ("criar/reformar página de vendas" → este protocolo).
5. Iniciar coleta de depoimentos de beta-testers (destrava a seção de prova social, hoje vazia por não haver prova real).

## Gatilho de retomada

Diga **"continuar a especialização do protocolo FlowNC"** → abrir este arquivo + `00-MAPEAMENTO-AJUSTES.md` e seguir o Caminho A a partir do primeiro item não riscado.
