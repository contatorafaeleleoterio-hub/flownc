# Frente: Refatoração da Página de Vendas — Plano de Execução

**Criado:** 2026-07-06 · **Status:** planejado — **NÃO iniciar antes de concluir o backlog `AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`** (tarefas 1–14).
**Motivação (reportado pelo Mestre):** o plano anterior não atende mais — foi criada só 1 página quando a pesquisa previa **3 variações (A, B e C)**; diversos critérios definidos não foram atendidos; a estratégia de copy precisa ser **completamente revisada**.
**Regra desta frente:** estratégia antes de implementação. Nada de copy definitiva, layout ou código até a etapa 13. A página atual (`site/`) está NO AR capturando leads — **não tocar em produção** durante o planejamento.
**Documentação:** um documento por assunto, criado na etapa correspondente dentro desta pasta. Contratos canônicos continuam em `docs/marketing/` (fluxo propor → aprovar → aplicar).

> **▶ PRÓXIMA SESSÃO (decisão do Mestre, 06/07/2026 — prioridade revista):** antes de retomar a implementação da auditoria/backlog técnico, a próxima sessão é **exclusivamente pesquisa e estratégia de copy** — etapas **3, 4, 5 e 6** desta frente + um **Banco de Ideias de Copy** (`BANCO-DE-IDEIAS-COPY.md`). Escopo: entender produto/diferenciais/público/proposta de valor/dores a fundo, pesquisar boas práticas consolidadas de copywriting (sem reproduzir conteúdo protegido), e produzir **múltiplas variações** de headlines, subheadlines, propostas de valor, CTAs, abordagens por público e ângulos narrativos — cada uma comparada (forças, limites, quando usar). **Sem implementação, layout ou copy final.** Etapa 1 (arquivamento de docs) e etapa 2 (auditoria da página) podem ficar para depois; o foco é a base estratégica. Concluída e documentada essa sessão, retomar a auditoria/implementações técnicas na ordem já estabelecida.

> **⏸ PIVÔ (Mestre, 2026-07-09):** foco passa a ser **exclusivamente a Versão 4 (D) — Storytelling** (`ESTRUTURA-D-STORYTELLING.md`), com **usinagem como protagonista visual** e **sistema no mínimo (1–2 telas)**. As **Versões A/B/C ficam CONGELADAS** (mantidas, em pausa — não descartadas; `08/09/10` seguem válidas). Estratégia visual da etapa 11 já reescrita (v2) para esse arco. As etapas 12–14 seguem, mas sob o spine da Versão 4.

## Índice de acompanhamento (fonte única — riscar ao concluir, nunca remover nem renumerar)

1. Triagem da documentação de vendas — Executar o inventário `01`: propor arquivamentos e fusões ao Mestre. — **Modelo pequeno**
2. Auditoria da página atual vs. critérios — Comparar `site/` publicado com a pesquisa `04` e listar critérios não atendidos. — **Modelo intermediário**
3. ~~Estudo da proposta de valor — Consolidar o valor central do FlowNC por público (operador/dono).~~ — **Modelo intermediário** · ✅ concluída → `03-PROPOSTA-DE-VALOR.md`
4. ~~Levantamento de insumos da copy — Reunir números, provas, capturas e fatos verificáveis do produto.~~ — **Modelo intermediário** · ✅ concluída → `04-INSUMOS-COPY.md`
5. ~~Organização de benefícios, diferenciais e objeções — Matriz única a partir do banco de copy e da pesquisa.~~ — **Modelo pequeno** · ✅ concluída → `05-BENEFICIOS-OBJECOES.md`
6. ~~Estratégia de copy revisada — Nova estratégia completa (tom, ângulos, jornada, CTAs) substituindo a atual.~~ — **Modelo avançado** · ✅ concluída → `06-ESTRATEGIA-COPY.md` + `BANCO-DE-IDEIAS-COPY.md`
7. ~~Planejamento das 3 versões A/B/C — Definir ângulo, público e hipótese de teste de cada versão.~~ — **Modelo intermediário** · ✅ concluída → `07-VERSOES-ABC.md`
8. ~~Estrutura da Versão A — Esqueleto seção a seção (sem copy final, sem layout).~~ — **Modelo intermediário** · ✅ concluída → `08-ESTRUTURA-A.md`
9. ~~Estrutura da Versão B — Esqueleto seção a seção.~~ — **Modelo intermediário** · ✅ concluída → `09-ESTRUTURA-B.md`
10. ~~Estrutura da Versão C — Esqueleto seção a seção.~~ — **Modelo intermediário** · ✅ concluída → `10-ESTRUTURA-C.md`
11. ~~Planejamento dos elementos visuais — Diretrizes por seção (imagens/SVG/capturas) referenciando `02-DS`/`03-SPEC`.~~ — **Modelo intermediário** · ✅ concluída → `11-ELEMENTOS-VISUAIS.md`
12. ~~Planejamento dos componentes reutilizáveis — Componentes comuns às 3 versões (header, CTA, formulário, provas).~~ — **Modelo intermediário** · ✅ concluída → `12-COMPONENTES.md`
13. ~~Plano de implementação — Sessões de build em sandbox, roteamento A/B/C, medição e critérios de publicação.~~ — **Modelo intermediário** · ✅ concluída → `13-PLANO-IMPLEMENTACAO.md`
14. ~~Gate final da frente — Revisão do conjunto com o Mestre e liberação para execução.~~ — **Modelo pequeno** · ✅ handoff pronto (abaixo) → aguarda liberação do Mestre

## Handoff para execução (etapa 14)

**Planejamento fechado (03–13).** Todos os documentos produzidos e revisados nesta pasta. A frente sai de *planejamento* e fica pronta para **build**, que começa só após a liberação do Mestre.

**Encadeamento dos docs:** `03` valor → `04` insumos → `05` benefícios/objeções → `06` estratégia+banco de ideias → `07` 3 versões A/B/C → `08/09/10` estruturas → `11` elementos visuais → `12` componentes (15) → `13` plano de implementação (sandbox `site/v3/`, 8 sessões, roteamento, medição, critérios de publicação).

**Como executar:** seguir `13-PLANO-IMPLEMENTACAO.md` — sessões S1→S8, uma por vez com gate "pode seguir". Toda copy passa pelo contrato `docs/marketing/01-COPY-PAGINA.md` (propor→aprovar→aplicar). Produção (`site/`) intocada até o critério de publicação.

**Etapas 1 e 2 (adiadas):** triagem de docs e auditoria da página atual continuam abertas — não bloqueiam o build, mas ficam registradas como pendência da frente.

**Decisões do Mestre que travam a PUBLICAÇÃO (não o build):** Alerta nº 1 (número de tempo do ROI); qual dupla A/B/C estreia (default A×C ads-dono, B×C orgânico-operador); valores de fresa/hora-máquina; condição de fundador e preço pós-beta.

## Detalhe das etapas (1 documento por etapa)

| Etapa | Documento produzido | Conteúdo mínimo |
|---|---|---|
| 1 | atualiza `01-INVENTARIO-DOCUMENTACAO.md` | Lista aprovada do que arquivar/fundir/manter em `docs/marketing/`; `git mv` para `_arquivo/` + MANIFESTO após aprovação. |
| 2 | `02-AUDITORIA-PAGINA-ATUAL.md` | Critérios da pesquisa `04` item a item vs. página no ar; lista do que faltou (incl. as 3 variações). |
| 3 | `03-PROPOSTA-DE-VALOR.md` | Proposta de valor central + por público; o que a página atual comunica errado. |
| 4 | `04-INSUMOS-COPY.md` | Fatos verificáveis (tempo economizado, nº de testes, gravação atômica etc.), provas disponíveis e lacunas. |
| 5 | `05-BENEFICIOS-OBJECOES.md` | Matriz benefício → evidência → objeção → resposta (consolida `05-BANCO-DE-COPY v2`). |
| 6 | `06-ESTRATEGIA-COPY.md` + `BANCO-DE-IDEIAS-COPY.md` | Estratégia nova: tom, jornada, hierarquia de mensagens, CTAs por fase beta; substitui a anterior. **Banco de Ideias:** múltiplas variações de headlines, subheadlines, propostas de valor, CTAs, abordagens por público e ângulos narrativos, cada uma com forças/limites/quando-usar — base das versões A/B/C. |
| 7 | `07-VERSOES-ABC.md` | Ângulo, público-alvo, hipótese e métrica de sucesso de A, B e C. |
| 8–10 | `08-ESTRUTURA-A.md` / `09-ESTRUTURA-B.md` / `10-ESTRUTURA-C.md` | Seções ordenadas com propósito de cada uma (sem copy final). |
| 11 | `11-ELEMENTOS-VISUAIS.md` | Necessidades visuais por seção/versão; o que reaproveitar de `03-SPEC-IMAGENS`. |
| 12 | `12-COMPONENTES.md` | Componentes compartilhados A/B/C e variações permitidas. |
| 13 | `13-PLANO-IMPLEMENTACAO.md` | Sessões de build (sandbox `site/v3/` ou equivalente), rotas/medição A/B/C, gates, critérios de publicação. |
| 14 | atualiza este `00` | Índice riscado + handoff para execução. |

## Governança
- Gate "pode seguir" do Mestre ao fim de cada etapa.
- Copy: qualquer texto que for para o ar continuará passando pelo contrato `docs/marketing/01-COPY-PAGINA.md` na fase de execução.
- Início/fim de sessão: seguir a Regra Global de Acompanhamento (resumo curto + lista atualizada).
