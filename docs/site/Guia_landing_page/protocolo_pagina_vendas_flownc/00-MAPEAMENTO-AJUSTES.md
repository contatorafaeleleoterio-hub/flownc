# 00-MAPEAMENTO-AJUSTES — Especializar o protocolo genérico para o FlowNC

**O que é isto:** mapa de execução para transformar a cópia do protocolo genérico (`PROTOCOLO.md` + `ref/*` desta pasta) no **protocolo específico de página de vendas do FlowNC**. Toda decisão estratégica já está tomada aqui. O agente executor só redige — não decide, não inventa, não pesquisa fora das fontes listadas.

**Instrução ao executor:** trabalhar item a item na ordem do índice; ao terminar cada item, marcar ~~riscado~~ no índice; nunca alterar a pasta original `../protocolo_pagina_vendas/` (ela permanece genérica e intacta); manter o formato compacto/imperativo dos arquivos (tabelas > prosa, zero didatismo); PT-BR em tudo.

---

## Contexto em 5 linhas

O FlowNC é um **Editor CNC** desktop Windows (app local, .exe portátil — NÃO é SaaS) em fase beta gratuita. A página de vendas já existe, está no ar (Cloudflare Pages) e tem copy congelada por contrato. O protocolo genérico assume SaaS/B2B, coleta de inputs do zero, provas sociais disponíveis e entrega sem gate humano — as 4 premissas são falsas no FlowNC. A especialização consiste em: pré-preencher os inputs com fatos canônicos, fixar os branches já decididos, trocar o vocabulário SaaS por vocabulário de oficina CNC, integrar o fluxo obrigatório de contratos/aprovação do Mestre, e adicionar as seções que só existem no contexto FlowNC (SmartScreen, beta com expiração, gate de e-mail, backup automático).

## Decisões vinculantes (violação = defeito)

1. **Categoria oficial = "Editor CNC"** (decisão #16, `docs/_canonico/08-DECISOES.md`). "Edição em lote" é diferencial/feature, NUNCA categoria. Proibido em qualquer exemplo de copy do protocolo: "editor em lote", "editor de G-code em lote", "Editor CNC em lote".
2. **Texto do site só muda via contrato** `docs/marketing/01-COPY-PAGINA.md` (propor com marca 🔶 → Mestre aprova → aplicar no HTML → changelog). Proibido editar HTML direto. O protocolo especializado deve tornar isso uma FASE, não uma nota.
3. **Nunca inventar prova** (número, %, depoimento, logo, case). No FlowNC isso é agudo: **hoje não existe NENHUMA prova social real** (produto pré-lançamento). O protocolo deve tratar "sem provas" como estado padrão, não exceção.
4. **Gate humano obrigatório:** blueprint aprovado pelo Mestre ANTES de tocar contrato; contrato aprovado ANTES de tocar HTML. Fluxo global do Mestre: propor → aprovar → aplicar → registrar.
5. **Idioma fixo PT-BR** (público = oficina CNC brasileira). Remover a regra genérica "idioma do output = idioma do público-alvo".
6. **Commit de site/marketing NÃO bumpa a versão do app** (regra de versão só vale para `flownc/` e contrato visual do app). Registrar para o executor não bumpar à toa.
7. **Uma fonte por assunto** (governança da central): a ficha do produto (item 1) APONTA para os contratos canônicos; não copia parágrafos deles.

## Índice de execução

Formato: `N. Título — o quê — **modelo mínimo**`

1. ~~Criar `ref/flownc.md` (ficha do produto) — inputs da FASE 1 pré-preenchidos com fatos + fontes da tabela §A — **intermediário**~~
2. ~~Reescrever cabeçalho + escopo/fronteiras do `PROTOCOLO.md` — título FlowNC, quando usar este protocolo vs. os 4 fluxos vizinhos (tabela §B) — **intermediário**~~
3. ~~Reescrever FASE 1 do `PROTOCOLO.md` — de "coletar inputs" para "carregar `ref/flownc.md` + confirmar só deltas" — **intermediário**~~
4. ~~Reescrever FASE 2 do `PROTOCOLO.md` — branches resolvidos (§C): conversão=download-beta, ticket=baixo/decisão individual, canal=orgânico; pago/ABM viram apêndice dormente — **pequeno**~~
5. ~~Reescrever FASE 3 do `PROTOCOLO.md` — ordem de seções FlowNC (§D) + mapa de carregamento incluindo `ref/flownc.md` — **intermediário**~~
6. ~~Reescrever FASES 4–5 do `PROTOCOLO.md` — inserir os 2 gates do Mestre e o novo contrato de saída (§E): blueprint → 🔶 nos contratos 01/02/03 → aprovação → HTML em `docs/site/` — **intermediário**~~
7. ~~Especializar `ref/secoes.md` — vocabulário CNC nos blocos existentes + 5 seções novas (§D.2) + bloco "Prova social" reescrito para o estado sem-provas (§F) — **intermediário**~~
8. ~~Especializar `ref/copywriting.md` — CTAs reais do FlowNC, padrões de headline com exemplos CNC, glossário proibido/permitido (§G), tom "chão de fábrica" — **intermediário**~~
9. ~~Ajustar `ref/psicologia.md` — mapear cada princípio ao fato FlowNC real (§H); marcar os indisponíveis — **pequeno**~~
10. ~~Ajustar `ref/ux.md` — realidade do site (§I): página única responsiva, gate de e-mail como formulário, Cloudflare Pages, DS 02 manda no visual — **pequeno**~~
11. ~~Ajustar `ref/qualidade.md` — adicionar ao checklist os 8 itens FlowNC (§J) — **pequeno**~~
12. ~~Varredura final — greps de vocabulário proibido/residual (§K) + teste de mesa + conferir que todo caminho citado existe — **pequeno**~~
13. ~~Nota de encaixe institucional — seção final no `PROTOCOLO.md` propondo (sem aplicar) atualização do gatilho no `CLAUDE.md` do projeto e no `00-LEIA-ME.md` — **pequeno**~~

---

## Detalhamento

### §A — Ficha do produto (conteúdo do novo `ref/flownc.md`) → item 1

Reproduzir a tabela de inputs da FASE 1 do genérico, já preenchida. Cada linha: valor resumido em 1–2 frases + fonte canônica a consultar para o texto exato. NÃO copiar copy dos contratos para a ficha.

| # | Campo | Valor FlowNC | Fonte canônica |
|---|-------|--------------|----------------|
| 1 | Produto + categoria | FlowNC — **Editor CNC** desktop Windows; app local, .exe portátil (ZIP), funciona offline. Nunca descrever como SaaS/plataforma/web | `docs/_canonico/02-CONTEXTO-FLOWNC.md`, `08-DECISOES.md` #16 |
| 2 | Proposta de valor + diferencial | Diferencial = **edição em lote** de G-code (a mesma troca em N programas de uma vez) com segurança (backup automático, conferir antes de publicar). H1 e copy vigentes estão CONGELADOS | `docs/marketing/01-COPY-PAGINA.md` + `02-CONGELAMENTO-COPY-D.md` |
| 3 | Ação-alvo + microconversões | Macro: **baixar o beta grátis** (e-mail obrigatório antes do download — captura via Cloudflare D1). Micro: assistir demo/animação, ler guia SmartScreen, rolar até preço/FAQ | `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md`, `PLANO-CAPTURA-EMAIL.md`, `docs/site/wrangler.toml` |
| 4 | Persona primária | Programador/operador CNC BR e dono de oficina de usinagem pequena/média. Fala G-code (G54/G55, T01, offsets, "programas"), não fala corporativês. Decide sozinho, desconfiado de software novo, medo de corromper programa | `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` |
| 5 | Personas secundárias / comitê | Não há comitê de compra. No máximo dono ↔ programador na mesma oficina. Seções de "decisor corporativo" não se aplicam | `04-PESQUISA-PAGINA-VENDAS.md` |
| 6 | Provas reais | **NENHUMA disponível** (pré-lançamento: sem logos, depoimentos, cases, números de uso). Substitutos legítimos: demo real do app (vídeo/animação), garantia técnica verificável (backup automático antes de publicar), transparência do beta (grátis, expira 01/09/2026). Coleta de depoimentos de beta-testers = lacuna futura | estado do projeto (ver §F) |
| 7 | Tom / marca / restrições | PT-BR direto de oficina, sem jargão de marketing; explicar termo técnico só quando a persona não usaria. Visual: IBM Plex, azul marca `#2E6BE6`, laranja ação `#E85D04` — tokens no DS da página | `docs/marketing/02-DS-PAGINA.md` (+ `.html`), `VOZ-E-ESTRUTURA.md` |
| 8 | Canal de tráfego | Orgânico + direto (sem tráfego pago hoje). Referência GEO/AI SEO disponível para meta/estrutura | dossiê GEO em `docs/marketing/` |
| 9 | Ticket + complexidade | Hoje: beta gratuito (ticket zero, decisão individual, ciclo curto). Futuro: freemium + assinatura + perpétua — não prometer preço na página sem contrato | `docs/marketing/PRECIFICACAO.md` |

Incluir na ficha uma lista **"Objeções reais da persona"** (alimenta FAQ/Objeções, item 7): SmartScreen/"Windows bloqueou" (exe sem assinatura até o lançamento; guia visual já existe no site); medo de corromper o programa (resposta: backup automático + Conferir antes de Publicar); "funciona com meu controle/dialeto?" (Fanuc etc.); "preciso de internet?" (não — app local); "vai ficar pago? e meu beta?" (expira 01/09/2026, transparência); "o .exe não abre" (extrair o ZIP antes).

### §B — Escopo e fronteiras (tabela a inserir no topo do `PROTOCOLO.md`) → item 2

Este protocolo cobre **criar página nova ou reformar estruturalmente uma página existente** (blueprint seção a seção). Ele NÃO substitui os fluxos vizinhos — tabela de despacho:

| Situação | Fluxo correto |
|---|---|
| Página nova / reforma estrutural (seções, ordem, blueprint) | **ESTE protocolo** |
| Gerar copy nova em massa a partir de briefing | `central_rafael/protocolos/PROTOCOLO-COPY-POR-BRIEFING-v1.0.md` |
| Mudança pontual de texto no ar | fluxo direto do contrato `01-COPY-PAGINA.md` (ver `00-LEIA-ME.md`) |
| Revisar/auditar copy existente | `docs/marketing/PROTOCOLO-REVISAO-COPY.md` |
| Organizar pastas produção/refino/versões do site | `docs/operacional/PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` |
| Roteiro de vídeo/demo/animação | `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md` |

Regra de entrada: TODA execução deste protocolo começa lendo `docs/marketing/00-LEIA-ME.md` + os contratos relevantes (01/02/03) para saber o que já está no ar e congelado.

### §C — Branches resolvidos → item 4

Substituir a FASE 2 genérica por valores fixos + nota de quando revisitar:

- **CONVERSÃO = `download-beta`** (variante própria, híbrido lead+trial): CTA de download grátis com e-mail antes; ênfase em risco zero (grátis, local, backup automático) e honestidade sobre o beta. Os padrões genéricos de CTA "Agendar demo / Falar com especialista / Criar conta" NÃO se aplicam.
- **TICKET = `baixo`** (decisão individual, ciclo curto) — mas a página pode ser longa MESMO em ticket baixo, porque a desconfiança da persona exige demonstração + objeções (SmartScreen, segurança do arquivo). Registrar essa exceção à regra genérica "ticket baixo → página curta": no FlowNC o comprimento é ditado pela **desconfiança**, não pelo preço.
- **CANAL = `orgânico/direto`**. Manter `pago` e `outbound-ABM` como apêndice dormente de 3 linhas (reativar quando houver anúncio), não apagar.
- Revisitar branches quando: começar tráfego pago; beta virar produto pago; existirem provas reais.

### §D — Ordem de seções FlowNC → itens 5 e 7

**D.1 — Ordem base especializada** (substituir a ordem genérica; conferir contra a página D no ar antes de fechar — a página real vence):
`Hero (H1 congelado + CTA download) → Demo/Animação → Problema (dor de editar 1 a 1) → Solução (fluxo Conferir→Publicar) → Benefícios → Segurança do arquivo (backup) → Como instalar + SmartScreen → Aviso Beta/expiração → FAQ (com objeções fundidas) → CTA final + gate de e-mail → Rodapé (privacidade/termos)`

**D.2 — Seções NOVAS a adicionar no `ref/secoes.md`** (mesmo formato dos blocos existentes: objetivo · responde · elementos · copy · erros · converte-porque):
1. **Demo/Animação do produto** — prova visual substituta da prova social; espelho do fluxo real do app (nunca inventar tela); plano de animação já existe (`docs/PLANEJAMENTO/`, plano da animação-demo, 33 passos).
2. **Guia SmartScreen / instalação** — neutraliza a objeção nº 1 do download de .exe; passo a passo visual; tom de transparência ("por que o aviso aparece").
3. **Aviso de Beta + expiração** — honestidade como gatilho de confiança; data real 01/09/2026; o que acontece depois; sem escassez fabricada.
4. **Gate de e-mail (formulário de download)** — substitui o bloco genérico "Formulário": 1 campo só (e-mail), microcopy LGPD/privacidade, feedback pós-envio, link para `privacidade.html`.
5. **Segurança do arquivo (backup automático)** — anti-objeção central da persona ("e se corromper meu programa?"); mostrar Conferir→Publicar; é a versão FlowNC da seção "Garantia".

**D.3 — Ajustes nos blocos existentes do `ref/secoes.md`:** trocar todos os exemplos SaaS por CNC; "Prova social" → ver §F; "ROI/Resultados" → rebaixar para dormente (sem números reais hoje; proibido estimar ganho de tempo sem medição — quando houver, usar estrutura de cálculo rotulada); "Cases" → dormente até existirem beta-testers com depoimento; "Objeções" → fundir no FAQ (ticket baixo) usando a lista de objeções da ficha §A.

### §E — Contrato de saída especializado → item 6

Substituir a FASE 5 genérica por um fluxo em 3 estágios com 2 gates:

1. **Estágio 1 — Blueprint** (saída deste protocolo): documento seção a seção (mesmo conteúdo do contrato genérico: copy final, elementos, hierarquia, wireframe textual, checklist, lacunas). Salvar em `docs/marketing/` com nome `BLUEPRINT-PAGINA-<nome>-<data>.md`. **GATE: aprovação do Mestre.**
2. **Estágio 2 — Contratos**: transportar o blueprint aprovado para os contratos com marca 🔶 PROPOSTA (texto → `01-COPY-PAGINA.md`; visual → `02-DS-PAGINA.md`; imagem → ficha em `03-SPEC-IMAGENS.md`). **GATE: aprovação do Mestre em cada contrato.**
3. **Estágio 3 — HTML**: aplicar em `docs/site/` (a página D é responsiva — desktop e mobile são o MESMO arquivo `index.html`; `mobile.html` é só redirect, não editar conteúdo nele). Trabalho em andamento vai para a área de refino do protocolo de organização do site, nunca direto em produção. Remover marcas 🔶, registrar changelog no contrato. Deploy: Cloudflare Pages — **confirmar o diretório de publicação no `docs/site/wrangler.toml` antes** (o site foi movido de `site/` para `docs/site/`; instruções antigas de deploy podem apontar o caminho velho).

Remover do genérico: "Não gerar código" (no FlowNC a entrega final É o HTML, mas só no estágio 3) e "idioma = idioma do público" (fixar PT-BR).

### §F — Prova social no estado "sem provas" → item 7

Reescrever o bloco "Prova social" do `ref/secoes.md` com esta lógica: estado padrão do FlowNC = **zero provas reais**. Então: (a) NÃO montar seção de logos/depoimentos/números de uso — nem com placeholder; (b) redirecionar a função persuasiva para os substitutos: demo real (transparência visual), garantia técnica (backup), honestidade do beta; (c) instruir a coletar prova durante o beta (depoimento de tester com nome+cidade+máquina) e só então ativar a seção; (d) manter proibição absoluta de prova fabricada, incluindo "número de downloads" não verificado e avaliações genéricas.

### §G — Glossário de vocabulário → item 8

Inserir no `ref/copywriting.md` uma tabela proibido→permitido:

| Proibido (por quê) | Usar |
|---|---|
| "editor em lote" / "editor de G-code em lote" / "Editor CNC em lote" (viola decisão #16) | "Editor CNC" (categoria) + "edição em lote" (feature) |
| SaaS, plataforma, solução em nuvem, conta, login (produto é app local) | app/programa para Windows, instala e usa, funciona offline |
| "Agendar demo", "Falar com especialista", "Criar conta grátis" (CTAs de outro modelo) | CTA canônico de download do contrato 01 (ler o texto congelado; mudar = proposta 🔶) |
| "líder de mercado", "revolucione sua usinagem", hipérbole sem prova | benefício concreto verificável no app |
| corporativês ("stakeholders", "ROI", "implantação", "onboarding") | tempo de máquina parada, programas, setup, "no seu computador" |
| qualquer % ou número de ganho não medido | estrutura qualitativa ("de um em um" vs "de uma vez") ou cálculo rotulado como exemplo |

Padrões de headline: manter os 5 moldes genéricos, mas reescrever cada exemplo em contexto CNC usando o `05-BANCO-DE-COPY v2.md` como celeiro (não inventar ângulo novo — os ângulos pesquisados, incl. ★ "máquina rodando sem parar", estão em `04-PESQUISA-PAGINA-VENDAS.md`). Registrar que o H1 vigente está congelado — headlines novas são para páginas/variantes futuras, não para trocar o H1 sem proposta.

### §H — Psicologia mapeada ao real → item 9

Na tabela do `ref/psicologia.md`, adicionar coluna ou nota "status FlowNC": prova social = **indisponível** (ver §F); autoridade = parcial (feito por quem programa CNC — só se o Mestre aprovar essa linha; sem selos/certificações hoje); escassez = usar SOMENTE a expiração real do beta (01/09/2026), nada de "últimas vagas"; reciprocidade = o próprio beta grátis (+ guia SmartScreen como conteúdo útil); loss aversion = tempo perdido editando programa por programa e risco de erro manual — SEM quantificar sem medição; ancoragem = indisponível até existir preço público; compromisso/consistência = micro (ver demo) → macro (baixar); fluência/information gap/halo/redução de incerteza = valem como estão.

### §I — UX na realidade do site → item 10

Ajustar `ref/ux.md`: (a) formulário = gate de e-mail de 1 campo antes do download (D1) — regras de "idealmente <5 campos" viram "exatamente 1"; (b) desktop e mobile = mesma página responsiva (não existe mais página mobile separada); (c) performance: página estática no Cloudflare Pages, imagens otimizadas conforme `03-SPEC-IMAGENS.md`; (d) tokens visuais (cor, fonte, espaçamento) vêm do `02-DS-PAGINA.md` — o ref não redefine visual, aponta pro contrato; (e) sticky CTA mobile mantido; attention ratio 1:1 mantido (única macro = download).

### §J — Checklist de qualidade FlowNC → item 11

Adicionar ao checklist do `ref/qualidade.md` (mantendo os genéricos):
- [ ] Categoria = "Editor CNC" em toda copy; zero ocorrência dos termos proibidos da decisão #16.
- [ ] Nenhum vocabulário SaaS/nuvem/conta (glossário §G).
- [ ] Todo texto proposto passou (ou vai passar) pelo contrato 01 com 🔶 — nada aplicado direto no HTML.
- [ ] Nenhuma prova social/número de uso na página enquanto não existir prova real coletada.
- [ ] Objeções SmartScreen + segurança do arquivo (backup) respondidas na página.
- [ ] Beta: expiração real informada; gate de e-mail com microcopy de privacidade + link para `privacidade.html`.
- [ ] Página única responsiva (sem editar `mobile.html`); testar visual em largura mobile e desktop.
- [ ] Blueprint salvo em `docs/marketing/` e aprovado pelo Mestre antes de tocar contrato.

### §K — Varredura final → item 12

1. Grep nos 7 arquivos da pasta especializada: `SaaS|B2B|plataforma|Agendar demo|Falar com especialista|Criar conta|comitê|checkout|assinar` → só podem sobrar ocorrências explicitamente marcadas como contra-exemplo ou apêndice dormente.
2. Grep termos proibidos: `editor em lote|editor de G-code em lote|Editor CNC em lote` → 0 fora do glossário/decisão.
3. Conferir que todo caminho de arquivo citado existe no repo (atenção: site mora em `docs/site/`, marketing em `docs/marketing/`).
4. Mapa de carregamento do `PROTOCOLO.md` referencia TODOS os refs, incluindo o novo `ref/flownc.md`.
5. Teste de mesa: simular "cria uma página para o recurso Editor 2D" e percorrer as fases — cada fase deve ter instrução acionável e os 2 gates devem aparecer.

---

## Pendências que dependem do Mestre (não executar sem aprovação)

1. `docs/marketing/00-LEIA-ME.md` ainda aponta `site/index.html` e `site/mobile.html` — o site mora em `docs/site/` e `mobile.html` virou redirect. Atualizar o LEIA-ME é mudança em doc canônico → propor ao Mestre.
2. Confirmar o deploy do Cloudflare Pages pós-mudança de pasta (memória antiga manda publicar de dentro de `site/`).
3. Decidir destino final da pasta do protocolo: permanecer em `docs/site/Guia_landing_page/` ou mover para `docs/operacional/` (onde vivem os protocolos) / `central_rafael/protocolos/` (se for reutilizável entre projetos — este é específico do FlowNC, então operacional é o recomendado).
4. Adicionar linha na tabela de gatilhos do `CLAUDE.md` do projeto ("criar/reformar página de vendas" → este protocolo) — CLAUDE.md só muda com aprovação.
5. Iniciar coleta de depoimentos de beta-testers (destrava §F no futuro).
