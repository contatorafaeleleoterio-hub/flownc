# PROTOCOLO — Página de Vendas SaaS/B2B

Núcleo executável. Leia este arquivo por inteiro antes de agir. Carregue `ref/*` só quando o mapa mandar.

## OBJETIVO
Converter visitante qualificado na ação-alvo com mínimo atrito. Todo elemento que não aumenta conversão ou não reduz incerteza → remover.

## FLUXO (não pule fases)
1. COLETAR inputs (tabela abaixo). Inferir do projeto; perguntar só bloqueadores.
2. DECIDIR branches (conversão · ticket · canal).
3. MONTAR blueprint seção a seção (carregando refs).
4. AUDITAR (checklist).
5. ENTREGAR (contrato de saída).

## FASE 1 — INPUTS
Preencher cada campo antes de montar. Inferir de código/README/docs do projeto; marcar o que faltar.

| # | Campo | Uso |
|---|-------|-----|
| 1 | Produto + categoria SaaS/B2B | define linguagem e seções |
| 2 | Proposta de valor + diferencial | headline/subheadline |
| 3 | Ação-alvo (macroconversão) + microconversões | CTA + branch conversão |
| 4 | Persona primária (cargo, dores, objeções, linguagem) | copy e ordem |
| 5 | Personas secundárias / comitê | objeções, FAQ |
| 6 | Provas REAIS (logos, depoimentos, cases, números, selos) | prova social, ROI, cases |
| 7 | Tom / marca / restrições visuais | estilo de copy e UX |
| 8 | Canal de tráfego (pago/orgânico/outbound-ABM) | branch canal |
| 9 | Ticket + complexidade da venda | branch ticket |

### Regras de coleta (obrigatórias)
- INFERIR o máximo do contexto do projeto antes de perguntar.
- PERGUNTAR em UMA rodada única; só o que for bloqueador E não-inferível. Agrupar perguntas.
- NUNCA inventar prova, número, percentual, estatística, depoimento ou logo. Sem prova real → usar faixa/hipótese rotulada ("estimativa", "exemplo") ou omitir a seção.
- Se campo 6 vazio → priorizar seções que não dependem de prova; sinalizar lacuna no output.

## FASE 2 — BRANCHES
Selecionar um valor por eixo. Definem CTA, seções e profundidade.

- CONVERSÃO:
  - `lead` (demo/contato/orçamento) → CTA de baixo compromisso; ênfase em qualificação; formulário curto.
  - `trial` (teste/beta/freemium/waitlist) → CTA "testar/começar grátis"; ênfase em risco zero e rapidez de setup.
  - `venda` (checkout direto) → CTA de compra; ênfase em oferta, preço, garantia, urgência.
- TICKET:
  - `alto` (comitê, ciclo longo) → INCLUIR: Problema, Solução, ROI, Cases, Objeções, FAQ extenso, prova densa. Página longa.
  - `baixo` (decisão individual/rápida) → ENXUGAR: Hero, Benefícios, Prova curta, FAQ curto, CTA. Página curta e direta.
- CANAL:
  - `pago` → hero com match exato da promessa do anúncio; menos navegação; 1 conversão só.
  - `orgânico` → mais contexto/educação no topo; permitir escaneabilidade.
  - `outbound-ABM` → personalizar por conta/segmento; prova social do mesmo nicho.

## FASE 3 — MONTAGEM
Ordem base (ajustar por branch):
`Hero → Benefícios → Prova social → Funcionalidades/Demo → Problema → Solução → ROI → Cases → FAQ → Objeções → CTA final → Rodapé`
- `ticket baixo`: remover ROI, Cases longos, Objeções separadas (fundir no FAQ).
- `venda`: inserir Oferta/Preço/Garantia antes do CTA final.
- Cada Problema listado DEVE ter Benefício/Solução correspondente. Sem órfãos.
- Uma única ação-alvo repetida ao longo da página (hero + meio + final + sticky).

### Mapa de carregamento (ler ref só quando entrar na atividade)
| Atividade | Carregar |
|-----------|----------|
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

## FASE 5 — SAÍDA (contrato)
Entregar um **blueprint da página**, seção a seção, contendo:
1. Nome da seção + objetivo (1 linha).
2. Copy final: headline / subheadline / bullets / microcopy / texto exato do CTA.
3. Elementos: imagem/vídeo/prova/ícone especificados (o quê mostrar; se prova, qual prova real).
4. Ordem/hierarquia na página.
Ao final:
5. Wireframe textual (esqueleto da página em ordem).
6. Checklist de qualidade preenchido.
7. Lista de lacunas/decisões pendentes (ex.: provas faltantes a coletar).
Não gerar código, salvo se o projeto exigir explicitamente. Idioma do output = idioma do público-alvo.
