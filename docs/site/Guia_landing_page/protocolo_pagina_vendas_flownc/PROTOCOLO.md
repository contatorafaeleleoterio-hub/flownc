# PROTOCOLO — Página de Vendas do FlowNC

Núcleo executável. Leia este arquivo por inteiro antes de agir. Carregue `ref/*` só quando o mapa mandar.

## QUANDO USAR ESTE PROTOCOLO

Cobre **criar página nova ou reformar estruturalmente uma página existente** (blueprint seção a
seção). Não substitui os fluxos vizinhos — tabela de despacho:

| Situação | Fluxo correto |
|---|---|
| Página nova / reforma estrutural (seções, ordem, blueprint) | **ESTE protocolo** |
| Gerar copy nova em massa a partir de briefing | `central_rafael/protocolos/PROTOCOLO-COPY-POR-BRIEFING-v1.0.md` |
| Mudança pontual de texto no ar | fluxo direto do contrato `01-COPY-PAGINA.md` (ver `00-LEIA-ME.md`) |
| Revisar/auditar copy existente | `docs/marketing/PROTOCOLO-REVISAO-COPY.md` |
| Organizar pastas produção/refino/versões do site | `docs/operacional/PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` |
| Roteiro de vídeo/demo/animação | `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md` |

**Regra de entrada:** toda execução deste protocolo começa lendo `docs/marketing/00-LEIA-ME.md` +
os 3 contratos — `01-COPY-PAGINA.md` (texto), `02-DS-PAGINA.md` (visual), `03-SPEC-IMAGENS.md`
(imagens) — para saber o que já está no ar e congelado. Daqui em diante, atalho "contrato 01/02/03".

## OBJETIVO
Converter visitante qualificado na ação-alvo com mínimo atrito. Todo elemento que não aumenta conversão ou não reduz incerteza → remover.

## FLUXO (não pule fases)
1. COLETAR inputs (tabela abaixo). Inferir do projeto; perguntar só bloqueadores.
2. DECIDIR branches (conversão · ticket · canal).
3. MONTAR blueprint seção a seção (carregando refs).
4. AUDITAR (checklist).
5. ENTREGAR (contrato de saída).

## FASE 1 — INPUTS
Carregar `ref/flownc.md` (já preenchido) — não coletar do zero. Perguntar ao Mestre, em UMA
rodada única, só os campos que mudaram desde a última execução (ex.: data do beta, novo dialeto
suportado). Não repetir a coleta genérica.

### Regras de coleta (obrigatórias)
- NUNCA inventar prova, número, percentual, estatística, depoimento ou logo. Sem prova real →
  usar faixa/hipótese rotulada ("estimativa", "exemplo") ou omitir a seção.
- Campo 6 de `ref/flownc.md` (provas reais) está vazio por padrão — priorizar seções que não
  dependem de prova; sinalizar lacuna no output.

## FASE 2 — BRANCHES
Valores fixos do FlowNC (não redecidir a cada execução):

- **CONVERSÃO = `download-beta`** (híbrido lead+trial): CTA de download grátis com e-mail antes;
  ênfase em risco zero (grátis, local, backup automático) e honestidade sobre o beta. Os padrões
  "Agendar demo / Falar com especialista / Criar conta" NÃO se aplicam.
- **TICKET = `baixo`** (decisão individual, ciclo curto) — exceção à regra genérica "ticket baixo
  → página curta": no FlowNC o comprimento é ditado pela **desconfiança** da persona, não pelo
  preço; a página pode ser longa mesmo em ticket baixo, porque exige demonstração + objeções
  (SmartScreen, segurança do arquivo).
- **CANAL = `orgânico/direto`** (sem tráfego pago hoje).

**Apêndice dormente (reativar quando houver anúncio pago):**
- `pago` → hero com match exato da promessa do anúncio; menos navegação; 1 conversão só.
- `outbound-ABM` → personalizar por conta/segmento; prova social do mesmo nicho.
- Revisitar os 3 branches quando: começar tráfego pago; beta virar produto pago; existirem provas reais.

## FASE 3 — MONTAGEM
Ordem base FlowNC (conferir contra a página real em `docs/site/` antes de fechar — a página no ar
vence em caso de conflito):
`Hero (H1 congelado + CTA download) → Demo/Animação → Problema (dor de editar 1 a 1) → Solução (fluxo Conferir→Publicar) → Benefícios → Segurança do arquivo (backup) → Como instalar + SmartScreen → Aviso Beta/expiração → FAQ (com objeções fundidas) → CTA final + gate de e-mail → Rodapé (privacidade/termos)`
- Cada Problema listado DEVE ter Benefício/Solução correspondente. Sem órfãos.
- Uma única ação-alvo repetida ao longo da página (hero + meio + final + sticky).

### Mapa de carregamento (ler ref só quando entrar na atividade)
| Atividade | Carregar |
|-----------|----------|
| Ficha do produto (inputs pré-preenchidos) | `ref/flownc.md` |
| Especificar qualquer bloco/seção | `ref/secoes.md` |
| Escrever headline, subheadline, bullets, CTA, tom | `ref/copywriting.md` |
| Aplicar gatilho mental/persuasão | `ref/psicologia.md` |
| Definir layout, hierarquia, mobile, formulário, performance | `ref/ux.md` |
| Antes de entregar (auditar) | `ref/qualidade.md` |

Carregar sob demanda, não tudo de uma vez. Descarregar da atenção após usar.

## FASE 4 — AUDITORIA
Rodar checklist completo de `ref/qualidade.md`. Não entregar com item reprovado. Checklist mínimo inline:
- [ ] Todos os inputs preenchidos ou lacuna sinalizada.
- [ ] Uma única macroconversão; CTA consistente.
- [ ] Nenhum número/prova inventado.
- [ ] Cada problema mapeia um benefício/solução.
- [ ] Sem redundância entre seções.
- [ ] Ordem coerente com os branches escolhidos.

## FASE 5 — SAÍDA (contrato em 3 estágios, com aprovação do Mestre entre eles)

**Estágio 1 — Blueprint.** Documento seção a seção, contendo:
1. Nome da seção + objetivo (1 linha).
2. Copy final: headline / subheadline / bullets / microcopy / texto exato do CTA.
3. Elementos: imagem/vídeo/prova/ícone especificados (o quê mostrar; se prova, qual prova real).
4. Ordem/hierarquia na página.
5. Wireframe textual (esqueleto da página em ordem).
6. Checklist de qualidade preenchido (`ref/qualidade.md`).
7. Lista de lacunas/decisões pendentes (ex.: provas faltantes a coletar).

Salvar em `docs/marketing/BLUEPRINT-PAGINA-<nome>-<data>.md`.

**GATE 1 — aprovação do Mestre no blueprint.** Não avançar sem ela.

**Estágio 2 — Contratos.** Transportar o blueprint aprovado para os contratos com marca 🔶
PROPOSTA: texto → `01-COPY-PAGINA.md`; visual → `02-DS-PAGINA.md`; imagem → ficha em
`03-SPEC-IMAGENS.md`.

**GATE 2 — aprovação do Mestre em cada contrato.** Não avançar sem ela.

**Estágio 3 — HTML.** Aplicar em `docs/site/` (página responsiva — desktop e mobile são o MESMO
`index.html`; `mobile.html` é só redirect, não editar conteúdo nele). Trabalho em andamento vai
para a área de refino do protocolo de organização do site, nunca direto em produção. Remover
marcas 🔶, registrar changelog no contrato. Deploy: Cloudflare Pages — confirmar o diretório de
publicação em `docs/site/wrangler.toml` antes.

## NOTA — encaixe institucional (proposta 🔶, não aplicada)

Este protocolo especializado ainda não está referenciado nos gatilhos oficiais do projeto. Fica
registrada aqui a **proposta** — sem aplicar — de duas mudanças que dependem de aprovação do
Mestre:

1. `CLAUDE.md` do projeto (tabela de gatilhos): adicionar a linha "criar/reformar página de vendas
   estruturalmente" → apontar para este `PROTOCOLO.md`.
2. `docs/marketing/00-LEIA-ME.md`: referenciar este protocolo como o fluxo correto para páginas
   novas/reformas estruturais (hoje ele só documenta o papel dos contratos 01/02/03).

🔶 Nenhum dos dois arquivos foi tocado por esta nota — só o Mestre aprova e aplica.
