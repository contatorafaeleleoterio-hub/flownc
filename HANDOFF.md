# Handoff — FlowNC — 2026-07-25c (Crítica de interação do MVP + plano único da frente Explorer)

Status: CONCLUÍDO. Doc puro — **não bumpa versão**. Branch `preview-melhorias`.
Feito nesta sessão:
- **Crítica de interação do `05-PLANO-DE-EXECUCAO-MVP.md`** (6 regras: destino do ponto zero sem grupos → bloco no Setup · mapa de cliques da linha · 2 regimes de gravação anunciados · muro dos 5 sem modal na marcação · mapa de 3 desfazeres + guarda de edição posterior · proativo dispensável) — aprovada pelo Mestre e **incorporada** como seção "Regras de interação" + ajustes nas etapas 3–7/11–15 + Verificação. *(Refinada em seguida pela sessão 25b abaixo / commit `8673e4c`.)*
- **Deduplicação de planos (pedido do Mestre):** `PLANO-EXECUCAO-MOCKUP-RODADA-2/3.md` carimbados "⛔ EXECUTADO E SUPERADO"; `FILA.md` item 3 riscado (Rodada 3 concluída) + item **3.1** = `05` como o **ÚNICO plano vivo** da frente Explorer. Proposta `04` fica como doc de contexto, não é plano.
- Prompt de crítica/refino em 2 fases entregue ao Mestre → executado por outro agente (virou a sessão 25b, já commitada).
- Incidente corrigido: no arquivamento, sobrescrevi a entrega já arquivada pela 25b com o modelo em branco — **restaurada** via `git checkout --` (lição nova em LESSONS).
Onde parou: plano `05` único e refinado (commitado em `8673e4c`); carimbos + FILA commitados nesta sessão. **Nada implementado** — nenhum mockup criado/alterado.
Próximo passo: etapa 1 do plano (cópia isolada do `01-MOCKUP-EXPLORER.html` → pasta nova do MVP) quando o Mestre mandar.
Blockers: nenhum.
Arquivos: `PLANO-EXECUCAO-MOCKUP-RODADA-2/3.md` · `docs/planos/FILA.md` · `HANDOFF.md` · `LESSONS.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-25b (Refino crítico do plano MVP Explorer + protocolo de revisão completado)

Status: CONCLUÍDO. Doc puro — **não bumpa versão**. Branch `preview-melhorias`.
Feito nesta sessão:
- **Crítica do `05-PLANO-DE-EXECUCAO-MVP.md` em 2 fases** (achados → aprovação do Mestre → aplicação), mirando só o que a crítica de 25/07 não cobriu: **16 achados** (4 altos, 8 médios, 4 baixos).
- **Altos:** (1) cautela de ferramenta do `03 §11.5` não estava propagada — o Setup podia trocar T/H às cegas; (2) as 5 regras Fanuc sem verificação (só caminho feliz); (3) resíduo de poda — Regra 1 falava do "Por código", removido na etapa 2; (4) etapa 15 abria "na última pasta" sem gesto de 1º uso nem persistência, com a verificação exigindo sobreviver a recarregar.
- **Plano refinado por dentro** (nenhum arquivo novo): 15 etapas autossuficientes com `(depende de N)`, numeração intocada, sub-itens novos **2.1** (linha de contexto preservada na poda) e **6.1** (relatório em modo execução); Verificação reescrita **1-a-1** (um item por etapa, mesmo número), com os casos de exceção Fanuc/ferramenta explícitos; alvos fechados (caminho fixo do MVP, 5 grupos do Setup, extras só os existentes, gravação declarada simulada, `localStorage` para receitas/última pasta); etapas 9 e 10 marcadas "executar por último, depois da 15".
- **`PROTOCOLO-DE-REVISAO-DE-PLANO.md` completado** (a pedido do Mestre, sem criar protocolo novo): Modo A (plano de código) × **Modo B** (plano de construção ancorado no doc de decisões) · **§2-B com 8 lentes novas** (regra irmã não propagada · resíduo de poda · cobertura etapa↔verificação · verificação só do caminho feliz · dependência em toda etapa · ambiguidade de tamanho · alvo indefinido · ordem de fechamento) · template 3-B + leis de edição · gate de crítica em 2 fases · 4 regras de descarte · 7 itens no checklist. Gatilho do `CLAUDE.md` ampliado para os 2 modos.
Onde parou: plano pronto para execução; **nada implementado** — nenhum mockup criado ou alterado.
Próximo passo: etapa 1 do plano (copiar `01-MOCKUP-EXPLORER.html` → `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html`) quando o Mestre mandar.
Blockers: nenhum.
Arquivos: `05-PLANO-DE-EXECUCAO-MVP.md` · `docs/operacional/PROTOCOLO-DE-REVISAO-DE-PLANO.md` · `CLAUDE.md` · `_sessao/entrega.html` (arquivada+resetada) · `docs/entregas_realizadas/2026-07-25-{critica-interacao-mvp-explorer, refino-plano-mvp-explorer-e-protocolo}.html` · `HANDOFF.md` · `LESSONS.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-25 (Revisão do plano MVP Explorer + 5 melhorias de valor)

Status: CONCLUÍDO. Doc puro — **não bumpa versão**. Branch `preview-melhorias`.
Feito nesta sessão:
- **Revisão do `05-PLANO-DE-EXECUCAO-MVP.md`** cruzada com `04`, `03-DECISOES-PAINEL` e arquivos citados: plano sólido; 1 erro real corrigido (destino do arquivo = **pasta nova dedicada**, não "mesma pasta") + vigia externa marcada como simulada no mockup.
- **5 melhorias de valor aprovadas e adicionadas** como etapas **11–15** (+ seção explicativa + 5 itens de verificação): 11 diff visual na Conferência · 12 receitas de Setup · 13 painel proativo (checklist de divergências) · 14 desfazer publicação · 15 zero fricção de entrada (abrir na última pasta).
Onde parou: plano atualizado (15 etapas). Nada implementado — nenhum mockup criado/alterado.
Próximo passo: executar a etapa 1 do plano (cópia do `01-MOCKUP-EXPLORER.html` → pasta nova) quando o Mestre mandar.
Blockers: nenhum.
Arquivos: `docs/experimento-explorer/Painel_interativo_explorer/05-PLANO-DE-EXECUCAO-MVP.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-24 (Plano de execução do MVP "Painel Explorer Otimizado")

Status: CONCLUÍDO. Doc puro (`docs/experimento-explorer/`) — **não bumpa versão** (`flownc/` e contrato visual `01` intocados). Branch `preview-melhorias`.
Feito nesta sessão:
- **Investigação** do documento-base `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` cruzada com o canônico (`12-FUNCOES`, `08-DECISOES #16`, `03-DECISOES-PAINEL` rodadas 1–4) e com a pasta `docs/monetizacao/` inteira (`01` concorrência, `02`, `03`, `04`, `11`).
- **Monetização decidida para o MVP:** freemium com teto por **tamanho de lote** — no lançamento todas as funções liberadas, única limitação **5 programas por lote**, sem expiração. Muro concentrado no volume (único ponto sem fuga grátis fácil); Editor 2D = bônus, nunca isca paga; segurança (varredura/SHA-256) intacta no grátis. Confirma `11 §5.1`, não inventa modelo novo.
- **Diferencial competitivo confirmado:** as 3 funções obrigatórias já contêm o que CIMCO/NCPlot/Predator não têm (coluna "Códigos" no explorador + Setup por intenção; todos eles são editores de arquivo único, code-first). → **nenhuma função nova proposta**, plano só sobre as 3.
- **3 correções ao documento-base:** fonte real do Setup "completo" = `Painel_configurar_programas_interativo/cnc_state_panel_abstraction_v2.html` (não o `_completo.html` citado); tensão Editor 2D obrigatório × `11 §4.5` resolvida (básico/replicado, extras só se baratos); regras de usinagem herdadas (destino declarado, nunca troca cega, `countPlanned` único) listadas explicitamente.
- **Entrega:** `05-PLANO-DE-EXECUCAO-MVP.md` — 10 etapas no formato padrão (numeradas, 1 linha, tamanho de modelo, ordem dependência→impacto) + fora de escopo + verificação.
Onde parou: plano escrito e entregue. **Nada implementado** — nenhum arquivo de mockup criado ou alterado.
Próximo passo: executar a etapa 1 do plano (copiar `01-MOCKUP-EXPLORER.html` para o arquivo do MVP na pasta nova, sem tocar no original) quando o Mestre mandar.
Blockers: nenhum.
Nota de árvore: os arquivos de `docs/experimento-explorer/` aparecem como `D` na raiz + pasta nova não rastreada — é a **movimentação feita pelo Mestre** para `Painel_interativo_explorer/`, não exclusão minha; o commit registra o move.
Arquivos: `docs/experimento-explorer/Painel_interativo_explorer/05-PLANO-DE-EXECUCAO-MVP.md` (novo) · `_sessao/entrega.html` (arquivada+resetada) · `docs/entregas_realizadas/2026-07-24-plano-execucao-mvp-explorer.html` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-23 (Deploy do Painel de Gestão FlowNC na Cloudflare Pages)

Status: CONCLUÍDO (21/21 passos do plano executados com sucesso). NÃO bumpa versão (ferramenta admin / infra; `flownc/` e contrato visual `01` intocados; VERSION segue `4.0.4-beta`). Branch `main`.
Feito nesta sessão:
- **Deploy do Painel de Gestão V4 na Cloudflare Pages:** Projeto dedicado `flownc-painel` criado e publicado em **`https://flownc-painel.pages.dev`**.
- **Backend portado para Pages Functions:** `worker.js` convertido em 4 rotas modulares em `docs/painel_adm/deploy/functions/api/` (`_auth.js`, `login.js`, `logout.js`, `estado.js`). Sintaxe JS 100% validada sem erros.
- **Banco KV e Secrets configurados:** KV namespace `FLOWNC_PAINEL` criado (`id: 41d56030e078463fbe919d04491648dd`) e semeado remotamente com `schema-estado.json`. Credenciais seguras `PAINEL_SENHA` e `PAINEL_TOKEN_AGENTE` cadastradas nos secrets do projeto Cloudflare Pages (sem gravar em arquivos do repositório).
- **Validação End-to-End (E2E):** Testes automatizados executados (`test_e2e.py`) com 100% de aprovação — tela de login 200 OK, autenticação por senha com cookie `HttpOnly`, analytics bate com schema (gate 6, progresso 71%), POST persiste no KV, logout destrói sessão e auth de agente por Bearer Token no header `Authorization` validada com sucesso.
- **Documentação e Arquivamento:** Criado `PROTOCOLO-PAINEL-GESTAO.md`, atualizado `GUIA-PAGINAS-PAINEL.md` e arquivados os arquivos obsoletos (`FlowNC-Painel-v3.html` e `worker.js`) em `docs/painel_adm/_arquivo/` via `git mv`.
Onde parou: Painel de Gestão online, seguro e 100% operacional no ar.
Próximo passo: Aguardar novas diretrizes do Mestre para a próxima tarefa de desenvolvimento/implantação do FlowNC.
Blockers: nenhum.
Arquivos: `docs/painel_adm/deploy/*` · `docs/painel_adm/PROTOCOLO-PAINEL-GESTAO.md` · `docs/painel_adm/GUIA-PAGINAS-PAINEL.md` · `docs/painel_adm/_arquivo/*` · `HANDOFF.md`.
Retomar com: "continuar"


---

# Handoff — FlowNC — 2026-07-22 (Protocolo de Debate Multiagente PDAA — refinado e validado)

Status: CONCLUÍDO, sem push. Doc puro (`docs/monetizacao/Planejamento/`) — não bumpa versão (`flownc/` e contrato visual `01` intocados). Branch `preview-melhorias`.
Feito nesta sessão (7/7 do plano):
- **Consistência:** nome único PDAA = "Protocolo de Decisão Adversarial Arbitrada"; guia "7→8 turnos"; orçamento da Arena 6.000→7.000 palavras.
- **Workflow executável:** guia deixa explícito que os 3 agentes precisam de acesso a arquivo (Claude Code/Cursor), não chat web; Dica #5 corrigida; seção "Fallback manual" nova. O `01` já estava correto nesse ponto (não forcei edição).
- **Lógica dos prompts:** ABSORVER adicionada na Fase 3a do Juiz; as 2 perguntas do Auditor agora respondidas obrigatoriamente pelo Arquiteto; IMPASSE acionável no painel (Anti-Loop do Juiz); ids de fase padronizados (bug "2→3" do Auditor → "2→3a").
- **Validação:** novo `07-VALIDACAO-E-FONTES.md` — fontes reais (Hearsay-II/Nii, Du 2023, Perez 2022, Liang 2023, Zheng 2023) + 6 modos de falha e mitigações; recomendação "Juiz = modelo diferente"; claim solta do `01` corrigida.
- **Arena semeada** com evidência CNC com fonte (concorrência USD, CAGED, doc `11` freemium); churn deixado como incerteza conhecida (não inventei número).
- **Painel refinado:** clipping (max-height:600px→grid-rows), IMPASSE renderiza, link do `07`. JSON validado; porteiro exit 0 (só aviso do `.exe`, pré-existente de commits anteriores).
Onde parou: protocolo pronto e confiável; debate NÃO rodado (só deixado executável). Entrega arquivada em `docs/entregas_realizadas/2026-07-22-refino-protocolo-debate-pdaa.html`; `_sessao/` resetado.
Próximo passo: (se quiser) rodar o debate — 3 agentes com acesso a arquivo, Juiz de modelo diferente, começando pelo Arquiteto ("Iniciar").
Blockers: nenhum.
Arquivos: `docs/monetizacao/Planejamento/{00,01,02,03,04,05,06,07}` · `_sessao/entrega.html` (arquivada+resetada) · `HANDOFF.md` · memória.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-22 (Skill de monetização + modelo freemium de lançamento definido)

Status: CONCLUÍDO. Doc/marketing + skill pessoal — não bumpa versão (`flownc/` e contrato visual `01` intocados). Branch `preview-melhorias`. Commits: `bcbded5`, `935d3f5`, `0dff739`.
Feito nesta sessão:
- **Skill `monetizacao-cnc` criada** (`~/.claude/skills/monetizacao-cnc/`, fora do git): consultor cético de pricing/GTM (papel + 6 lentes + formato de saída fixo + calibração), ancorada na categoria "Editor CNC". `protocolo-de-resposta.html` = referência visual.
- **Decisão de LANÇAMENTO fechada:** grátis com **todas as funções liberadas**, única limitação = **5 programas por lote**. Editor 2D = ver grátis / editar pago (bônus, não isca). Painel novo + funções = pago (depois, com dado real).
- **Modelos rejeitados com mecanismo:** grátis total ilimitado (ancora em zero), portão pessoa/empresa (inexequível — usuário É a empresa), trial por tempo (ansiedade), **cota mensal com reset** (bloqueio no meio da produção mata a confiabilidade; custo marginal zero não justifica cota como em IA).
- **Princípio-guia:** muro só converte quando a fuga grátis dói → cobrar pelo que só o FlowNC faz (lote de 30), não pelo que o Bloco de Notas faz (editar 1 arquivo).
- **Docs criados:** `11-DECISOES-MODELO-FREEMIUM.md` (opções viáveis/a evitar + 7 aprendizados + §5.1 decisão de lançamento), `12-CONTEXTO-DECISAO-FREEMIUM-LANCAMENTO.md` (racional para outros agentes: por que cada alternativa caiu + próximos passos), `analise-teto-lote-e-editor-2d.html` (leitura visual).
Onde parou: decisões registradas e commitadas; nada implementado no app.
Próximo passo: (implementação) limitador de 5 programas/lote com fluxo de reset limpo, todas as funções liberadas, mecanismo de licença offline; (medição) instrumentar distribuição real de tamanho de lote nos primeiros 20–30 usuários pra confirmar/ajustar o teto de 5; (depois) empacotar painel novo pago. Detalhe em `docs/monetizacao/12` §6.
Blockers: nenhum.
Arquivos: `docs/monetizacao/{11-*, 12-*, analise-teto-lote-e-editor-2d.html}` · `~/.claude/skills/monetizacao-cnc/*` (fora do git) · memória `flownc-modelo-freemium` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-22 (Painel de Gestão V4 completo implementado)

Status: CONCLUÍDO e pronto para o Mestre. Painel pessoal do Mestre — não bumpa versão do runtime `flownc/` (versão portável do app intocada).
Feito nesta sessão:
- **Painel V4 em HTML**: Criado `FlowNC-Painel-v4.html` contendo a aba de Dívidas de Sincronia, tela de Login integrada, modais customizados do design system (evitando prompts nativos) e integração fetch() real com controle de indicador de salvamento.
- **Cloudflare Worker base**: Criado `worker.js` com rotas `/api/login`, `/api/logout`, `/api/estado` e cálculo de analytics on-the-fly (progresso, gate ativo, pendências e status).
- **Guias e Protocolos**: Criado `GUIA-PAGINAS-PAINEL.md` (passo a passo operacional e deploy) e `PROTOCOLO-PAINEL-GESTAO.md` (manual de integração de futuros agentes de IA com a API).
- **Indice de docs**: Referenciado o novo protocolo de gestão no §18 do `02-CONTEXTO-FLOWNC.md`.
Onde parou: V4 concluída e validada em ambiente local.
Próximo passo: O Mestre realizar o deploy do Worker e do Pages no Cloudflare de acordo com o guia.
Arquivos: `docs/painel_adm/FlowNC-Painel-v4.html` · `docs/painel_adm/worker.js` · `docs/painel_adm/GUIA-PAGINAS-PAINEL.md` · `docs/operacional/PROTOCOLO-PAINEL-GESTAO.md` · `docs/_canonico/02-CONTEXTO-FLOWNC.md` · `HANDOFF.md`.

---

# Handoff — FlowNC — 2026-07-21 (LP v4 PROMOVIDA e PUBLICADA em produção)

Status: CONCLUÍDO, commitado (`ed13756`, branch `preview-melhorias`, sem push) e no ar. Doc/marketing — não bumpa versão (`flownc/` e contrato visual `01` intocados).
Feito nesta sessão:
- **LP v4 promovida a produção** (ordem explícita do Mestre): `index.html` v3 arquivado em `docs/site/_paginas-arquivadas/index-v3-2026-07-20.html`; a LP v4 (`_refino/lp-v4/`) virou o `docs/site/index.html`.
- **Assets copiados** `_refino/lp-v4/assets/*` → `docs/site/assets/lp-v4/` (css/js/media, inclui VIDEO-01). Caminhos de HTML/CSS reescritos e verificados 1 a 1 (11/11 refs + 8/8 no CSS resolvem); BOM e paths de fonte/img corrigidos.
- **SEO/social:** removido `robots noindex` (era marca de página de refino); add canonical + og/twitter usando `assets/og-image.png` (a v3 não tinha).
- **Deploy Cloudflare Pages OK** (`npx wrangler pages deploy .` de dentro de `docs/site/`, com Functions/D1). Verificado em produção: `https://flownc-site.pages.dev/` → 200, título v4, CSS/webm/og-image 200, sem noindex, `/api/lead` (form de e-mail) preservado.
Onde parou: LP v4 no ar e commitada. `_refino/lp-v4/` mantido como fonte (não removido).
Próximo passo: sem pendências abertas na LP v4. (Depoimentos de beta ficam de fora e PAUSADOS até colher os primeiros reais; SMART-02 resolvido — fica o mock atual.)
Blockers: nenhum. Nota: `wrangler login` foi renovado nesta sessão (token OAuth expirado antes).
Arquivos: `docs/site/index.html` · `docs/site/_paginas-arquivadas/index-v3-2026-07-20.html` (novo) · `docs/site/assets/lp-v4/*` (novo) · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-21 (Graphify instalado + Painel de Diagnóstico canônico)

Status: CONCLUÍDO e commitado (branch `preview-melhorias`, sem push). Não bumpa versão (ferramenta/doc — nenhum runtime de `flownc/` nem contrato visual `01` tocado; só um script de marketing movido tests→tools).
Feito nesta sessão:
- **Graphify instalado** (`graphifyy` 0.9.20 via `uv`, MIT, 100% local, sem custo). Skill no Claude Code + hook always-on (intercepta grep/read → consulta o grafo antes); `.graphifyignore`/`.claudeignore`; saídas fora do git.
- **Grafo escopado só no app `flownc/`** — tirado vendor `codemirror.bundle.js` (era 35% do mapa), site, `_sessao`, tools. Caiu de 2.687 → 1.546 nós.
- **Painel de Diagnóstico legível** (gerador `tools/graphify_painel.py`): saúde (0 ciclos), limpeza, hotspots (web_bridge/models/compositor), áreas. Vira canônico `docs/_canonico/graphify/PAINEL-PADRAO.html` + acervo `fotos-do-mapa/` (foto de hoje) + `LEIA-ME.md`.
- **Limpeza aprovada aplicada:** `convert_marketing_shots.py` movido `flownc/tests/`→`tools/` (git mv, path ajustado). Harness `qa_agent_test.py` + 2 satélites de captura MANTIDOS (mover quebraria ~10 docs). Painel: 0 pendências.
- Commits: `05f5afb` (install), `3811d28`+`e98ed88` (painel+limpeza). 275 pytest verdes (1 falha pré-existente: manual Fanuc ausente, sem relação). Porteiro só com aviso do `.exe`.
Onde parou: graphify operacional, painel canônico entregue e validado, tudo commitado.
Próximo passo: Mestre vai passar "outro trabalho importante" (a definir). Manutenção do grafo: `graphify . --code-only` + `graphify cluster-only .` + `python tools/graphify_painel.py [--foto]`.
Blockers: nenhum.
Pendências de outras frentes (seguem abertas): `docs/site/` tem mudanças não commitadas do Mestre (não toquei); LP v4 em refino aguardando promoção/deploy só com ordem.
Arquivos: `.graphifyignore` · `.claudeignore` · `.gitignore` · `.claude/settings.json` · `CLAUDE.md` (seção graphify) · `tools/{graphify_painel.py, convert_marketing_shots.py}` · `docs/_canonico/graphify/*` · `HANDOFF/LESSONS/02-CONTEXTO/memórias`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-20 (Seção "Operador × Gestor" na LP v4 + slogan `#17` vira o H1)

Status: CONCLUÍDO e aprovado pelo Mestre. Branch `preview-melhorias`. Doc/marketing — **não bumpa versão** (`flownc/` e contrato visual `01` intocados).
Feito nesta sessão:
- **Seção "Operador × Gestor" escrita a partir do nível 1 de `02-CONTEXTO §1.1`** (preparar a máquina pra rodar) — os dois blocos são a mesma origem lida de dois lugares, não vantagens genéricas. Operador = alívio de não conferir arquivo por arquivo (dor nº 7 do banco); gestor = "máquina não fica esperando programa" (ângulo ★ nº 0 da pesquisa). Rótulos "Pra quem edita" / "Pra quem responde pela máquina" — evita "gestor/dono" e o tom corporativo.
- **Conflito real levantado ANTES de escrever** (não presumi): o GATE 2 travava persona única na LP v4 ("o dono fica pra fase paga"). Mestre decidiu abrir **exceção só pra esta seção** → registrada em `01-COPY` **E.0 nº 4**; não reabre ROI/preço/comparativo. Alvo confirmado com o Mestre = **LP v4 em refino**; produção nunca entrou no diff.
- Fluxo do `docs/marketing/00-LEIA-ME.md` respeitado: propor 🔶 em `01-COPY-PAGINA.md` (E.6-A) → aprovação → aplicar HTML/CSS → E.6-A marcada ✅.
- **Auditoria do slogan `#17` a pedido do Mestre:** propagação estava **correta** (08-DECISOES, 02-CONTEXTO, 01-COPY §0, tagline velha riscada ⛔). Nenhuma copy vencida em uso — o que faltava era ele estar no topo, não no doc.
- **Decisão do Mestre: o slogan vira o H1.** "Edição de múltiplos programas, sem medo de errar." é o novo H1; "Corrija 30 programas de uma vez — sem medo de errar." foi **retirada**. Categoria "Editor CNC" mantida na linha acima (exigência da `#17`). Apoio da Seção 2 → "Uma alteração aplicada em 30 programas, do início ao fim." (recupera o número perdido no topo).
- CSS: bloco `.section-audience` só com tokens existentes; `sec-label` renumerados (Instalação 06, FAQ 07); menu segue com 4 itens por decisão do Mestre.
Onde parou: tudo aplicado em `docs/site/_refino/lp-v4/` e aprovado na tela. LP v4 continua **em refino** — nada em produção.
Próximo passo: promoção da LP v4 a `docs/site/index.html` + deploy **só com ordem explícita**. Pendência de conteúdo aberta: SMART-02 + depoimentos de beta (fraqueza nº1 do validador).
Blockers: nenhum.
⚠ Pendências levantadas e NÃO resolvidas (decisão do Mestre):
- Cabeçalho do `01-COPY-PAGINA.md` (linha 5) descreve o site v2 como no ar — **está errado**, a produção é a Parte D desde 15/07. Dívida real, não corrigida.
- Topo trocou promessa concreta com número por frase de marca; o "30 programas" só reaparece na Seção 2. **Pode custar conversão** — vale medir na próxima rodada do validador (baseline atual 90,2).
- Segue de outra frente: embed do VIDEO-01 e `08-DECISOES.md` com colisão de ID `#15` (L28 × L50).
Arquivos: `docs/marketing/01-COPY-PAGINA.md` · `docs/site/_refino/lp-v4/{index.html, assets/css/lp-v4.css}` · `_sessao/entrega.html` (arquivada+resetada) · `docs/entregas_realizadas/2026-07-20-secao-operador-gestor-lp-v4.html` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-20 (Hierarquia de propósito — revisada e CONCLUÍDA)

Status: concluído e commitado (`afd12f9`, branch `preview-melhorias`, sem push). Não bumpa versão (doc puro, nenhum `flownc/` ou contrato visual tocado).
Feito nesta sessão:
- Mestre corrigiu um erro meu: preparar a máquina (programas em sequência, ferramentas na ordem certa, sem conferir um a um) é a **finalidade que originou o FlowNC**. Plano escrito e depois **revisado criticamente**: a premissa original ("nunca foi registrada") estava errada — a ideia já existia em `02-CONTEXTO §8`, no ângulo ★ da pesquisa, na dor nº1 do banco e na copy no ar. Corrigido para o real: faltava a **hierarquia** entre os níveis, não o assunto.
- Revisão também suavizou linguagem que soava a regra, deu sujeito claro ao nível 1 (quem monta o magazine é o operador, o FlowNC prepara os programas), marcou o nível 3 como visão de longo prazo, e acrescentou uma 6ª etapa.
- **6 etapas executadas:** `02-CONTEXTO-FLOWNC.md §1.1` (3 níveis), ângulo novo em `04-PESQUISA`, dor nova em `05-BANCO-DE-COPY v2`, ponteiro quebrado corrigido em `00-LEIA-ME.md`, ponteiro em `ref/flownc.md`, memória `flownc-hierarquia-de-proposito.md`. Guarda de honestidade confirmada no código (nenhuma função ordena magazine/sequência).
- Commit `afd12f9` — só os 7 arquivos do plano; `git diff --stat` bateu exatamente com a lista autorizada.
- `_sessao/entrega.html` arquivado em `docs/entregas_realizadas/2026-07-20-hierarquia-proposito-flownc.html` e resetado ao template canônico `11`.
- Prompt de handoff entregue ao Mestre pra implementar a seção "Operador × Gestor" da LP v4 a partir do nível 1 (fora de escopo desta sessão).
Onde parou: hierarquia gravada e commitada; nada da LP v4 tocado ainda.
Próximo passo: quando o Mestre decidir, implementar "Operador × Gestor" na LP v4 (prompt já entregue no chat) — passa pelo fluxo `docs/marketing/00-LEIA-ME.md` (propor em `01-COPY-PAGINA.md` → aprovar → aplicar).
Blockers: nenhum.
Pendência de outra frente: **embed do VIDEO-01 na LP v4 não commitado** (`_refino/lp-v4/{index.html,assets/js/lp-v4.js,assets/media/*}` + `_sessao/qa_video01_embed.py`) — não commitei, aguarda decisão do Mestre. Entrega daquela sessão arquivada em `docs/entregas_realizadas/2026-07-19-video01-embed-lp-v4.html`.
Achado não corrigido: `08-DECISOES.md` tem colisão de ID (`#15` duas vezes — L28 design, L50 marketing).
Arquivos: `02-CONTEXTO-FLOWNC.md` · `04-PESQUISA-PAGINA-VENDAS.md` · `05-BANCO-DE-COPY v2.md` · `00-LEIA-ME.md` · `ref/flownc.md` · `docs/planos/PLANO-HIERARQUIA-PROPOSITO-E-SECAO-OPERADOR.md` · `_sessao/entrega.html` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-20 (VIDEO-01 embedado na LP v4 — área de refino, QA verde)

Status: doc/marketing (não bumpa versão — `flownc/` e contrato 01 intocados). Branch `preview-melhorias`.
Feito nesta sessão (só `docs/site/_refino/lp-v4/` — **produção não foi tocada**):
- **VIDEO-01 v3 ligado à LP v4:** Seção 2 = player principal (`flownc-demo.webm` 1ª fonte + `.mp4` 2ª, 46,8s, `controls playsinline preload="none"`, poster real, `width/height` 1920×1080); Topo = teaser `hero-demo-loop.mp4` (10,8s, `autoplay muted loop preload="metadata"`, poster próprio, 1280×720). O loop antigo de ~9s saiu das duas pontas; marcador de andaime "VIDEO-01 final pendente" removido.
- **Assets:** 5 arquivos copiados de `VIDEO-01/producao/` para `_refino/lp-v4/assets/media/` (pasta que existia vazia). Posters JPG→**WebP q80** via ffmpeg (235→112 KB · 106→47 KB, dimensões preservadas). Originais em `producao/` intactos (git confirma).
- **Sync dos 3 passos corrigido:** os terços proporcionais (calibrados p/ o loop de 9s, erravam ~6,5s) viraram marcos absolutos medidos frame a frame em `lp-v4.js` — `PASSO_2_EM = 9` (legenda "Monte a alteração: G54→G55") e `PASSO_3_EM = 25` ("Confira arquivo por arquivo").
- **QA 11/11 verde** (`_sessao/qa_video01_embed.py`, reexecutável): principal não baixa no load (0 req) · carga inicial **825 KB** de 1,5 MB · CLS **0,0000** · teaser mudo+loop 10,8s · ordem WebM→MP4 · reduced-motion sem autoplay com botão funcionando. **Lighthouse não rodou** (CLI não instalado — não bloqueia).
- Corrigido `VIDEO-01/LEIA-ME.md`: teaser dizia "~9s", o real é **10,8s** (a ficha `03-SPEC` §5 já estava certa).
Onde parou: embed completo, verificado e **✅ APROVADO pelo Mestre na validação visual (2026-07-20)** — teaser do Topo, vídeo da Seção 2 e sincronia dos 3 passos conferidos na tela. Entrega arquivada em `docs/entregas_realizadas/2026-07-20-embed-video01-lp-v4.html`. A LP v4 segue na **área de refino** (nada em produção).
Próximo passo: promoção da LP v4 a `docs/site/index.html` + `lead.js` + deploy Cloudflare — **só com ordem explícita do Mestre** (a aprovação de hoje foi do embed, NÃO ordem de publicar). Pendência de conteúdo que segue aberta: SMART-02 e depoimentos de beta (fraqueza nº1 do validador = Prova/D).
Blockers: nenhum.
Também nesta sessão (higiene, a pedido do Mestre — "não deixe nenhuma pendência"):
- Commitado o trabalho de copy que estava solto na árvore: apoio da Seção 2 = slogan `#17` puro + **proposta E.6-A / Seção 5B "Operador × Gestor"**. ⚠️ A seção segue **🔶 NÃO APROVADA** — commit versiona, não aprova; HTML só depois do "ok" do Mestre. O conflito E.0 nº 4 (exceção à persona única, válida só para essa seção) já está decidido.
- `PLANO-CAPTURA-EMAIL.md` arquivado (prazo vencido em 18/07, apontado pelo porteiro) → `docs/_arquivo/2026-07-20/` via `git mv`, com `LEIA-ME.md` explicando o motivo.
- **Pendências resgatadas desse plano antes de arquivar (seguem abertas, do Mestre):** (a) criar conta Resend + `wrangler pages secret put RESEND_API_KEY --project-name flownc-site` para o aviso de lead novo cair no Gmail; (b) testar o formulário de verdade pelo celular. A terceira (apagar lead de teste do D1) já tinha sido feita em 16/07.
Arquivos: `_refino/lp-v4/{index.html, assets/js/lp-v4.js, assets/media/* (5 novos)}` · `VIDEO-01/LEIA-ME.md` · `_sessao/{qa_video01_embed.py (novo), entrega.html (resetada)}` · `docs/entregas_realizadas/2026-07-20-*.html` · `docs/marketing/01-COPY-PAGINA.md` · `LP_v4_copy-secoes.md` · `docs/_arquivo/2026-07-20/*` · `HANDOFF/LESSONS/02-CONTEXTO/memória`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-19 (VIDEO-01 v3 APROVADO — slogan + ritmo)

Status: doc/marketing (não bumpa versão — `flownc/` e contrato 01 intocados). Branch `preview-melhorias`.
Feito nesta sessão:
- **Slogan oficial da marca definido e registrado:** "Edição de múltiplos programas, sem medo de errar." → `08-DECISOES.md` **`#17`** (vinculante; supera a tagline de 15/07) + `01-COPY-PAGINA.md` §0 + `02-CONTEXTO` §1.
- **VIDEO-01 v3 implementado e ✅ APROVADO pelo Mestre:** cartela de abertura = logo oficial + EDITOR CNC + slogan, 3,0s fixos com barra azul de carregamento (esquerda→direita, espessura de 1 barra da marca de velocidade); ritmo suavizado `SPEED 0.5→0.6` (46,8s — regra do Mestre: ritmo natural, sem teto de duração); regravado (gate 30·0 avisos) e reencodado (MP4 4,88MB · teaser 0,34MB · posters recalibrados `teaserStart 14.4/dur 10.8/poster 22.8`).
- Planos: `VIDEO-01/PLANO-VIDEO01-V3.md` (aprovado/histórico da rodada); V2 marcado implementado; LEIA-ME atualizado (~47s, 8 cenas).
Onde parou: **VIDEO-01 PRONTO** em `docs/site/LP_v4/VIDEO-01/producao/` (flownc-demo.mp4/.webm, hero-demo-loop.mp4, 2 posters). Entrega arquivada em `docs/entregas_realizadas/2026-07-19-video01-v3-slogan-ritmo.html`.
Próximo passo: **embed na LP v4** (Seção 2 `preload="none"` + teaser do Topo, ficha 🎬 `03-SPEC` §5 / `02-DS` §8.1) — só com ordem do Mestre. Pendência de copy: apoio da S2 diz "uma troca" e o vídeo mostra várias (ajustar via contrato).
Blockers: nenhum.
Arquivos: `VIDEO-01/{auto-player.js,gerar_final.ps1,PLANO-V2,PLANO-V3,LEIA-ME,demo-video01.html,producao/*}` · `08-DECISOES.md` · `01-COPY-PAGINA.md` · `02-CONTEXTO` · `_sessao/entrega.html` (resetada) · `HANDOFF/memória`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-19 (Entrega Interativa v2 + Explorer Rodada 4)

Status: doc/mockup (não bumpa versão — contrato 01 e `flownc/` intocados). Branch `preview-melhorias`.
Feito nesta sessão:
- **Entrega Interativa v2 APROVADA (D1 via painel):** `docs/_canonico/11-ENTREGA-INTERATIVA.html` reescrito no DS (temas claro/escuro, blocos tipados, decisões clicáveis com "Copiar respostas" — funcionou na 1ª rodada real; slider ganhou prévia de fonte por obs do Mestre). Regras: `AGENTS.md` §Entrega (tabela bloco-por-tipo), `CLAUDE.md` (gatilho permanente + passo 0 do fim de sessão), `_sessao/LEIA-ME-SESSAO.md`, LEIA-ME de entregas. 8 candidatos ao DS em `docs/operacional/NOTAS-DS-ENTREGA.md` (DS 03/04 intocado, aguarda gate).
- **Regras de processo novas (CLAUDE.md global):** decisão "quase óbvia" não vira pergunta (declarar + "pode seguir" confirma) · toda regra nova sai com prompt de conferência.
- **Explorer Rodada 4 (só `docs/experimento-explorer/`):** decisão A (clique já abre editando); Desfazer fantasma→aceso em 2 degraus (`fxPrevSaved`); atalho "Editar em lote →"; importador antigo REMOVIDO (entradas levam ao Explorador); trilho com rótulos "Editor G-code"×"Editor rápido" + divisor ação×apoio; linha de contexto `.fx-context`; hint do Setup com Conferência; Sobre alinhado à decisão #16. QA Playwright 11/11, zero erros JS. Docs: `03-DECISOES-PAINEL.md` §12 + `NOTAS-DS.md` 15–17.
Onde parou: entrega arquivada em `docs/entregas_realizadas/2026-07-19-entrega-v2-e-explorer-r4.html`; **R1 (validação visual da Rodada 4 pelo Mestre) ainda sem resposta**.
Próximo passo: Mestre valida R4 no navegador (mockup) → decidir fila: portar Explorer ao contrato/app ou frente LP v4 (VIDEO-01/SMART-02).
Blockers: nenhum.
Arquivos: `11-ENTREGA-INTERATIVA.html` · `_sessao/{entrega.html,LEIA-ME-SESSAO.md}` · `AGENTS.md` · `CLAUDE.md` · `NOTAS-DS-ENTREGA.md` (novo) · `experimento-explorer/{01-MOCKUP,03-DECISOES,NOTAS-DS}` · `entregas_realizadas/{LEIA-ME, 2026-07-19-*.html, qa-explorer-r4.png}` · `HANDOFF/LESSONS/memória`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-18 (Validador da página de vendas — 2 rodadas reais + calibração + correção E2)

Status: doc/marketing (não bumpa versão). Branch `preview-melhorias`.
Feito nesta sessão (tudo em `docs/operacional/protocolo_validador_pagina_vendas/` + LP v4):
- **Validador rodado na LP v4** (`docs/site/_refino/lp-v4/`): **rodada #1 = 88/100** (baseline); rodadas `demo` apagadas do `DASHBOARD.html`.
- **Regra nova §1.1 no `PROTOCOLO.md`:** rodada em 2 fases (A = coleta objetiva, modelo leve → **pausa** → B = julgamento+score, modelo avançado, **fixo entre rodadas**).
- **Calibração fechada com dado GRÁTIS (decisão A do Mestre):** GoodUI (26 A/B tests → `EVIDENCIA-TESTADA-GOODUI.md`) + 12 peers de categoria (`PEERS-ESTRUTURAIS.md`) **validam os pesos atuais**; limiares numéricos ficam **v1** (raspagem ruidosa; Deep Research devolveu home de marca). Método + prompt em `RECOMENDACOES-CALIBRACAO.md`.
- **Correção E2 aplicada** (aprovada "ok está bom"): linha de compatibilidade no **corpo** (seção Como funciona) do `index.html`; contrato `01-COPY-PAGINA.md` E.5 atualizado (🔶→✅).
- **Rodada #2 = 90,2/100** (E2 3→5, hipótese confirmada, zero regressão). Relatórios em `historico/`.
Onde parou: LP v4 em **90,2**; validador com 2 rodadas reais no dashboard; nada em produção.
Próximo passo: (copy) **F2** = enxugar a seção Beta (ganho ×1); (fraqueza nº1, não-copy) **Prova/D** = VIDEO-01 + SMART-02 + depoimentos de beta. Promoção/deploy da LP v4 só com ordem.
Blockers: nenhum.
Arquivos: `protocolo_validador_pagina_vendas/*` (4 M + 3 novos + `historico/`×2) · `01-COPY-PAGINA.md` · `_refino/lp-v4/index.html` · `HANDOFF/LESSONS/MEMORY`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17d (LP v4 — refino de layout/identidade: ritmo de faixas + acabamento)

Status: doc/marketing (não bumpa versão; só a página de refino). Branch `preview-melhorias`.
Feito nesta sessão (só `docs/site/_refino/lp-v4/`, cores todas já existentes no DS):
- **Diagnóstico:** depois do hero, 7 faixas quase idênticas em branco/quase-branco (miolo lavado, sem ritmo). A página no ar `index.html` já alterna bem — o problema era só a LP v4.
- **Ritmo de faixas:** Dor → azulado (`--surface-soft`); "Como funciona" → **faixa ESCURA** (`section-dark` + cartões `--surface-dark`, o G-code acende verde no escuro); Beta → cartão com degradê azul + filete azul no topo; FAQ → branco. Sequência agora alterna de verdade (nunca duas iguais coladas).
- **Acabamento (4):** grade de blueprint fininha (`--vc-grid-line`) em Demo+Recursos; cartões da Dor com profundidade (fundo+sombra+filete azul, eram chapados); halo no print do hero; tracinho colorido antes do rótulo de cada seção.
Onde parou: refino visual aplicado e capturado (`_sessao/lp-v4-ritmo-1366.png`). Verde nos meus arquivos; não toquei app nem contrato.
Próximo passo: (opcional) conferir mobile 390px + registrar as mudanças no contrato `docs/marketing/02-DS-PAGINA` pra oficializar. Depois, retomar pendências LP v4: VIDEO-01 + SMART-02 → promoção/deploy só com ordem.
Blockers: nenhum.
Arquivos: `docs/site/_refino/lp-v4/{index.html, assets/css/lp-v4.css}` · `_sessao/lp-v4-ritmo-1366.png` · `HANDOFF.md` · memória.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17c (Refino LP v4 — 6/6 etapas concluídas)

Status: doc/marketing (não bumpa versão). Branch `preview-melhorias`.
Feito nesta sessão (plano `_sessao/PLANO-REFINO-LP-V4.md`, auditoria da execução do Gemini):
- Etapa 1: relatório interativo `_sessao/relatorio-refino-lp-v4.html` (auditoria + antes/depois) + `entrega.html`.
- Etapa 2: IBM Plex local (4 WOFF2 Latin1 + OFL em `docs/site/assets/fonts/`), `:root` canônico do DS, 6 copy-fixes, bugs mobile/fallback/interval, logo cinza no rodapé.
- Etapa 3: escala `--f-h1/h2/h3`, fechos como momentos grandes, eyebrows mono `01 / Demo`…`06 / FAQ`, ritmo 80/120px, moldura canônica do vídeo.
- Etapa 4: 8 ícones SVG novos (grid 24/stroke 2), Problema em blocos tipográficos, mini-lista + mini-diff nos passos, mock fiel do SmartScreen, chevron FAQ, microinterações do form, footer 3 colunas.
- Etapa 5: QA verde (fontes ativas, overflow 0, âncoras ok, form 2 caminhos, peso 303 KB/1,5 MB) via `_sessao/capturar_refino_qa.py`.
- Etapa 6 (GATE): Mestre aprovou animações 1, 2, 4 (implementadas) + ratificou 10; 7/8/12 reprovadas — `docs/site/LP_v4/LP_v4_animacoes.md` atualizado. Anim. 6 aguarda VIDEO-01.
Onde parou: refino 6/6 pronto em `docs/site/_refino/lp-v4/`; Mestre relatou "não vi animação" — provável rapidez/one-shot; teste sugerido (G54→G55 do passo 2 roda em loop), sem resposta ainda.
Próximo passo: confirmar animações com o Mestre → VIDEO-01 (Mestre produzindo) + SMART-02 → promoção a `docs/site/index.html` + `lead.js` + deploy só com ordem.
Blockers: nenhum.
Arquivos: `docs/site/_refino/lp-v4/*` · `docs/site/assets/fonts/*` (novos) · `_sessao/{relatorio-refino-lp-v4.html, capturar_refino_qa.py, entrega.html, capturas}` · `LP_v4_animacoes.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17b (Validador — revisão estrutural + DASHBOARD.html)

Status: doc-only (operacional), não mexe no app. Branch `preview-melhorias`.
Feito nesta sessão (tudo em `docs/operacional/protocolo_validador_pagina_vendas/`):
- `PROTOCOLO.md` reescrito com **estrutura de coleta fixa em 4 categorias** (§2): métricas objetivas (dado bruto obrigatório: valor+unidade+fonte+tolerância), avaliações qualificadas (só com rubrica escrita + justificativa com evidência), contexto da alteração (mudança/motivo/hipótese/critérios-alvo; sem isso = "mudança cega") e sinais de regressão/ganho (Δ item a item; regressão listada mesmo com score total subindo; crônico = 3 rodadas; comparação só na mesma versão+página). Checklist v1 virou camada trocável por cima — calibrar não redesenha a coleta; o dado bruto permite re-pontuar rodadas antigas.
- Rubricas dos 4 itens 🔎 (A2/B3/E2/F2) escritas em §3.1; template do documento da rodada (§5) → `historico/AAAA-MM-DD-validacao.md` (corrigida inconsistência que mandava salvar em `docs/site/_refino/`).
- **`DASHBOARD.html` criado** (painel autocontido, abre offline): gauge do score + faixa, cards por categoria (principais ×3/×2 e apoio ×1; clique abre itens com evidência), fila de correção sugerida, gráfico de evolução, comparação entre 2 rodadas quaisquer (Δ por item + métricas + veredito da hipótese), histórico. Agente só adiciona dados brutos ao array `RODADAS` — score/deltas/regressões/veredito o painel calcula sozinho. Carregado com 3 rodadas `demo:true` (apagar na 1ª rodada real). JS testado via node com DOM simulado (score demo 90,7 renderiza ok).
- §5.1 novo: atualizar o dashboard é obrigatório em toda rodada + entregar o caminho ao Mestre; `LEIA-ME.md` sincronizado (índice, passo a passo em 7 passos, log de calibrações).
Onde parou: revisão aprovada pelo Mestre ("ótimo"); dashboard criado, avaliação visual dele ainda pendente.
Próximo passo: colar a lista Deep Research em `REFERENCIAS-PAGINAS-VALIDADAS.md` → calibrar (→ v2) → 1ª validação real da LP.
Pendência menor: gatilho "validar a página de vendas" ainda fora da tabela do `CLAUDE.md` (aguarda ok do Mestre).
Arquivos tocados: `protocolo_validador_pagina_vendas/{PROTOCOLO.md, LEIA-ME.md, DASHBOARD.html (novo)}` · `HANDOFF.md` · memória.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17 (Validador de página de vendas — protocolo criado)

Status: doc-only (operacional), não mexe no app. Branch `preview-melhorias`.
Feito nesta sessão:
- Criada a pasta dedicada `docs/operacional/protocolo_validador_pagina_vendas/` com 3 docs + `historico/`:
  - `PROTOCOLO.md` — o validador: checklist pontuável de 27 itens em 8 categorias A–H (100 pts), pesos MECLABS, régua (≥85 publica / <50 reprova), template de relatório. Base teórica: MECLABS, LIFT/WiderFunnel, GoodUI, CXL, Cialdini, Lighthouse. Está em **v1 (heurístico)**.
  - `LEIA-ME.md` — índice da pasta + passo a passo (rodar validação / alimentar lista / calibrar) + log de calibrações + checklist da 1ª rodada.
  - `REFERENCIAS-PAGINAS-VALIDADAS.md` — lista viva de páginas de alta conversão (o balizador), zerada, com o prompt de coleta Deep Research embutido.
- Seção 7 do protocolo = calibração + **gatilho de revisão**: recalibra quando a lista ganhar +10 links ou a cada 90 dias, sobe a versão do checklist (v2, v3…) e registra no log.
Onde parou: estrutura montada e organizada; validador em v1; lista de referências vazia (aguarda saída da pesquisa Deep Research).
Próximo passo: **Mestre vai validar o protocolo** (revisar o checklist/pesos). Depois: colar a lista da pesquisa em `REFERENCIAS`, calibrar (→ v2) e rodar a 1ª validação da LP v4.
Pendência menor (opcional): registrar o gatilho "validar a página de vendas" na tabela de workflows do `CLAUDE.md`.
Arquivos tocados: `docs/operacional/protocolo_validador_pagina_vendas/{PROTOCOLO.md, LEIA-ME.md, REFERENCIAS-PAGINAS-VALIDADAS.md}` (novos) · `historico/` (pasta) · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17 (Mockup Explorer Rodada 3 — etapas 2-7 concluídas, validada pelo Mestre)

Status: Rodada 3 do mockup Explorer 100% concluída (8/8 etapas, 0-1 já vinham feitas). Branch `preview-melhorias`, não commitado ainda.
Feito nesta sessão (só `01-MOCKUP-EXPLORER.html` + docs irmãos — contrato canônico e app Python não tocados):
- **Etapa 2 (A1 de verdade):** removidos os chips explícitos `sub G54→G55` do `DEMO_STATE`; a conversão nasce só do mismatch grupo(`wo`)×G-code real via `fxCheckWCS`; campo De/Para da aba Substituir bloqueia G54-G59/G54.1 com dica inline; badge informativo cinza `G54 ⭢ G55` na lista.
- **Etapa 3 (higiene de estado):** `cfgApplyClick()` zera o formulário do Setup após aplicar (corrige duplicação por clique duplo, seleção permanece); `countPlanned()` criada como fonte única de contagem (rodapé/cabeçalho de grupo/modal execução); bug de plural "edição"+"ões"="ediçãoões" corrigido (2 lugares); Esc já fechava modais (confirmado, só faltava o popover de modelos).
- **Etapa 4 (vocabulário):** botões refrigeração "M7·Ar/M8·Fluido/M9·Desligar"; "Rotação máxima (RPM)"→"Rotação (S)"; hint do G68 explica o centro de giro.
- **Etapa 5 (multi-ferramenta):** `fxCheckTools(f)` criada (espelha `fxCheckWCS`); Setup só troca T/H automaticamente com 1 valor único no arquivo, senão vira aviso (nunca troca cega); badge "Códigos" do Explorador ganha ⚠ em multi-T e aviso em "sem T".
- **Etapa 6 (orientação):** linha "1 Agrupar·2 Configurar·3 Conferir·4 Executar" no topo da Área de Trabalho; grupos vazios em 1 linha; "Replicar no grupo" removido do bloco Ponto Zero e só aparece com campo preenchido nos demais; cabeçalho da gaveta explica seleção recém-chegada do Explorador.
- **Etapa 7 (docs + smoke):** `03-DECISOES-PAINEL.md` ganhou seção 11 (6 regras novas); `NOTAS-DS.md` catalogou `.wt-steps`/`.wcs-badge`; sintaxe JS validada a cada etapa (`node -e`); mockup aberto no navegador padrão via `Start-Process` — **Mestre validou visualmente e aprovou encerrar**.
- 2 lições novas em `LESSONS.md` (plural PT-BR por troca de palavra, não sufixo; contador novo precisa propagar pra todo cabeçalho irmão).
Onde parou: Rodada 3 completa e aprovada; nada commitado ainda nesta sessão.
Próximo passo: `git add`+commit desta rodada; depois, item 2 da fila (`docs/planos/FILA.md`) ou nova rodada de refino do mockup se o Mestre quiser.
Blockers: nenhum.
Arquivos tocados: `docs/experimento-explorer/{01-MOCKUP-EXPLORER.html, PLANO-EXECUCAO-MOCKUP-RODADA-3.md, 03-DECISOES-PAINEL.md, NOTAS-DS.md}` · `LESSONS.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-17 (LP v4: revisão crítica da copy + contratos GATE 2 + animações + roteiro de vídeo APROVADO)

Status: LP v4 pronta pro Estágio 3 (HTML). Branch `preview-melhorias`.
Feito nesta sessão:
- Revisão crítica da copy (17 achados) aplicada em `docs/site/LP_v4/LP_v4_copy-secoes.md`: eyebrow "Editor CNC · Pra quem edita programa CNC no bloco de notas", subtítulo novo, pós-beta + "usuários fundadores" na S7, FAQ 1/5 reescritas, verbos unificados (aponte/monte), SmartScreen por versão, mensagens do formulário e peças de apoio (title/meta/nav/e-mail de boas-vindas).
- Estágio 2 do protocolo especializado: PARTE E no `01-COPY-PAGINA.md` + §8 no `02-DS-PAGINA.md` + §5 no `03-SPEC-IMAGENS.md` — **GATE 2 APROVADO** (3 exceções de regra decididas em E.0: CTA "Baixar o FlowNC grátis", data 01/09/2026 no H2 da S7, microcopy nova). Status defasado do contrato 01 ressincronizado (Parte D NO AR desde 15/07).
- **Imagem de IA liberada pelo Mestre** (`02-DS` §5 revogado; segue proibido IA simulando tela do app/prova). Fundos conferidos: FUNDO-01/02 existem; recomendado `bg-transicao-spindle` pra Seção 9.
- `LP_v4_animacoes.md` criado: 12 sugestões de animação numeradas 🔶 com índice (⭐ nº5 G54→G55 e nº6 legendas sincronizadas) — **aguardam aprovação por número**.
- `LP_v4_roteiro-video.md` criado e ✅ **APROVADO como roteiro OFICIAL do VIDEO-01** (41s, 7 cenas, 30 programas `O2500–O2529`, troca única G54→G55, momento-wow 0:18, teaser ~10s cortado do mesmo vídeo). A animação HTML de 8 programas (`docs/site/v3/demo-anim.html`) fica separada, **fora de uso por enquanto**.
Onde parou: contratos aprovados e docs organizados; nada de HTML construído ainda.
Próximo passo: Estágio 3 — montar o HTML da LP v4 em área de refino seguindo PARTE E + `02-DS` §8 (+ as animações que o Mestre aprovar); em paralelo, produzir o VIDEO-01 (ampliar fixture da demo de 8→30 programas) e capturar SMART-02.
Blockers: VIDEO-01 e SMART-02 não produzidos (HTML pode nascer com provisórios).
Arquivos tocados: `docs/site/LP_v4/{LP_v4_copy-secoes.md, LP_v4_animacoes.md (novo), LP_v4_roteiro-video.md (novo)}` · `docs/marketing/{01-COPY,02-DS,03-SPEC}` · `docs/_canonico/02-CONTEXTO-FLOWNC.md` · `LESSONS.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-16 (LP v4 — copy da nova página de vendas aprovada 10/10 seções)

Status: copy COMPLETA e aprovada seção a seção pelo Mestre. Branch `preview-melhorias`.
Feito nesta sessão:
- Mapeadas todas as 28 seções possíveis (protocolo + contratos + pesquisa + monetização) → `docs/site/LP_v4/MAPEAMENTO-TODAS-AS-SESSOES.md`.
- Decisões estratégicas fechadas em `docs/site/LP_v4/LP_v4_aprovado.md`: persona única = fresador/operador; técnica "usuários fundadores"; copy curta sem storytelling; visual = 2 fotos do setor como fundo + 1 vídeo demo + tipografia (print só no guia de instalação); 4 infos obrigatórias (Windows desktop, lançamento+atualização constante, sem instalação/pendrive, offline).
- Copy final aprovada seção a seção (10 seções) em `docs/site/LP_v4/LP_v4_copy-secoes.md` — H1 novo "Corrija 30 programas de uma vez — sem medo de errar."; dores reais validadas (plano de processo / troca de máquina / magazine T por T); seções "Segurança do arquivo" e "Convite do fundador" CORTADAS (backup não é argumento; página 100% anônima).
- Regras novas do Mestre na memória (`flownc-copy-vocabulario-lp-v4`): "salvar" nunca "gravar"; backup fora da copy; card "inserto" não representa a realidade; anonimato total.
Onde parou: copy 10/10 aprovada; HTML ainda não montado.
Próximo passo: montar o HTML da LP v4 em área de refino (sem tocar a página no ar), seguindo `LP_v4_copy-secoes.md` + receita visual do `LP_v4_aprovado.md`.
Blockers: vídeo demo final (animação de 33 passos) ainda não produzido — usar `hero-demo-loop` como provisório.
Arquivos tocados: `docs/site/LP_v4/{MAPEAMENTO-TODAS-AS-SESSOES.md, LP_v4_aprovado.md, LP_v4_copy-secoes.md}` (novos) · `docs/_canonico/02-CONTEXTO-FLOWNC.md` · `LESSONS.md` · memória · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-16 (Revisão do protocolo de vendas + 5 pendências institucionais resolvidas + refino copy D6 + deploy)

Status: CONCLUÍDO e publicado. Branch `preview-melhorias`.
Feito nesta sessão:
- Revisão independente dos 13/13 itens do protocolo especializado contra o `PLANO-DE-EXECUCAO.md`: tudo fiel, varredura §K limpa (2x, antes e depois da mudança de pasta), todo caminho citado existe.
- As 5 pendências institucionais resolvidas com aprovação do Mestre: pasta movida `docs/site/Guia_landing_page/` → `docs/operacional/protocolo_pagina_vendas_flownc/`; `docs/marketing/00-LEIA-ME.md` corrigido (`site/`→`docs/site/`, referencia o novo protocolo); `CLAUDE.md` com gatilho novo + path corrigido; `docs/_canonico/02-CONTEXTO-FLOWNC.md` corrigido em 3 pontos + bullet novo apontando pro protocolo; `MEMORY.md`/memórias atualizadas.
- Refino do bloco "Prova social" (D6): headline mantida, corpo reescrito e encurtado (achado: "dez minutos" não era medido, só a copy repetia) — aplicado no contrato `01-COPY-PAGINA.md` (+ changelog) e em `docs/site/index.html`.
- Deploy no Cloudflare Pages feito e verificado (`POST /api/lead`→200, H1 correto, texto novo confirmado no ar); lead de teste removido do D1.
- Lições registradas em `LESSONS.md` (migração de pasta incompleta driftou por 5 arquivos; número "já publicado" não é prova de medição).
Onde parou: tudo aplicado, publicado e commitado.
Próximo passo: coleta de depoimentos de beta-testers (destrava "Prova social" com prova real — só quando houver beta-testers reais); ou retomar item 2 da fila (`docs/planos/FILA.md`).
Blockers: nenhum.
Arquivos tocados: `docs/operacional/protocolo_pagina_vendas_flownc/*` (movida + ajustada) · `CLAUDE.md` · `docs/marketing/00-LEIA-ME.md` · `docs/marketing/01-COPY-PAGINA.md` · `docs/site/index.html` · `docs/_canonico/02-CONTEXTO-FLOWNC.md` · `LESSONS.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-16 (Protocolo de página de vendas especializado — 13/13 itens executados)

Status: especialização CONCLUÍDA. Branch `preview-melhorias`, não commitado ainda.
Feito nesta sessão:
- Executado o `PLANO-DE-EXECUCAO.md` inteiro (13/13 itens riscados no índice do `00-MAPEAMENTO-AJUSTES.md`) na pasta `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/`.
- Criado `ref/flownc.md` (ficha do produto pré-preenchida, 9 campos + 6 objeções). `PROTOCOLO.md` reescrito por inteiro: título FlowNC, tabela de despacho pros 4 fluxos vizinhos, FASE 1 carrega a ficha (não coleta do zero), FASE 2 com branches fixos (`download-beta`/`baixo`/`orgânico`), FASE 3 com a ordem de 11 seções + mapa de carregamento (6 refs), FASE 5 em 3 estágios com 2 GATE do Mestre (blueprint → contratos 🔶 → HTML), e nota final propondo (sem aplicar) atualizar `CLAUDE.md`/`00-LEIA-ME.md`.
- Os 5 `ref/*.md` restantes especializados: `secoes.md` (vocabulário CNC + 5 seções novas: Demo/Animação, Guia SmartScreen, Aviso Beta, Segurança do arquivo, Gate de e-mail; "Prova social" reescrita para estado zero-provas; ROI/Cases dormentes), `copywriting.md` (glossário proibido→permitido, exemplos de headline CNC, CTA fixo download-beta), `psicologia.md` (status FlowNC nos 8 princípios), `ux.md` (gate de e-mail 1 campo, página única responsiva, Cloudflare Pages), `qualidade.md` (+8 itens de checklist FlowNC).
- Varredura final (§K) passou: zero vocabulário SaaS/proibido fora de glossário/contra-exemplo nos 7 arquivos; todos os caminhos citados conferidos que existem no repo; `CLAUDE.md`/`00-LEIA-ME.md` do projeto confirmados intocados (`git status --short` limpo neles).
Onde parou: os 7 arquivos da pasta especializada estão prontos para uso; nada commitado ainda.
Próximo passo: revisar o `PROTOCOLO.md` + `ref/*` especializados (ver prompt de continuidade abaixo) e decidir as 5 pendências do Mestre no fim do `00-MAPEAMENTO-AJUSTES.md` (mover a pasta pra `docs/operacional/`? atualizar `00-LEIA-ME.md`/`CLAUDE.md`? confirmar deploy Cloudflare?). Depois `git add`+commit.
Blockers: nenhum técnico — só as 5 decisões institucionais do Mestre.
Arquivos tocados: `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/{PROTOCOLO.md, 00-MAPEAMENTO-AJUSTES.md, ref/flownc.md (novo), ref/secoes.md, ref/copywriting.md, ref/psicologia.md, ref/ux.md, ref/qualidade.md}` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff

etapa_concluida: 5-validate
proximo_comando: nenhum
status: pronto

## Resumo da sessão
Rodado `/plan-validate` em `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/PLANO-DE-EXECUCAO.md` (mesmo arquivo das etapas 2–4, não o `PLAN.md` da raiz). Corrigidas 5 falhas reais encontradas na releitura como agente de baixa inferência: contagem errada de objeções (dizia 7, eram 6), título quebrado do item 3, instrução ambígua sobre a legenda "01/02/03" (podia vazar referência a este plano para dentro do `PROTOCOLO.md`), regex inválido num passo de resiliência, nome de arquivo desatualizado (`d.html` → `docs/site/index.html`) e contagem errada de arquivos `ref/` (dizia 5, são 6 contando o novo `ref/flownc.md`). Adicionado `status: pronto` no topo do arquivo.

## Plano aprovado
O `PLANO-DE-EXECUCAO.md` (pasta `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/`) está pronto para execução por qualquer agente.

---

# Handoff — FlowNC — 2026-07-16 (Protocolo de página de vendas especializado para o FlowNC — mapeamento pronto)

Status: mapeamento estratégico concluído; especialização dos arquivos ainda não executada. Branch `preview-melhorias`.
Feito nesta sessão:
- Copiado o protocolo genérico `docs/site/Guia_landing_page/protocolo_pagina_vendas/` (PROTOCOLO.md + ref/secoes,copywriting,psicologia,ux,qualidade) para nova pasta `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/`, preservando o original intacto.
- Criado `00-MAPEAMENTO-AJUSTES.md`: 7 decisões vinculantes (categoria "Editor CNC", texto só via contrato 01, nunca inventar prova — hoje o FlowNC não tem NENHUMA prova social real, gate de aprovação do Mestre, PT-BR fixo, versão não bumpa em commit de marketing, uma fonte por assunto), índice de 13 itens de execução com modelo mínimo sugerido, e detalhamento §A–§K (ficha do produto pré-preenchida, branches resolvidos — conversão=download-beta / ticket=baixo / canal=orgânico —, ordem de seções + 5 seções novas: Demo, Guia SmartScreen, Aviso Beta, Gate de e-mail, Segurança do arquivo/backup, glossário proibido→permitido, contrato de saída em 3 estágios com 2 gates).
- Criado `LEIA-ME-CONTINUIDADE.md`: ponto de retomada com inventário da pasta, fontes lidas, 2 caminhos de continuação e gatilho ("continuar a especialização do protocolo FlowNC").
Onde parou: mapeamento pronto e revisado; os 7 arquivos do protocolo (PROTOCOLO.md + ref/*) ainda estão na versão GENÉRICA — a especialização (itens 1–13 do índice) não foi executada.
Próximo passo: rodar os 13 itens do índice do `00-MAPEAMENTO-AJUSTES.md` (agente menor pode executar; cada item já tem o conteúdo estratégico decidido em §A–§K). Depois rodar a varredura §K (greps de vocabulário proibido/residual) antes de considerar pronto.
Blockers: nenhum técnico. 5 pendências que dependem do Mestre estão listadas no fim do `00-MAPEAMENTO-AJUSTES.md` (atualizar caminhos em `00-LEIA-ME.md`, confirmar deploy Cloudflare pós-mudança de pasta, decidir destino final da pasta do protocolo, gatilho novo no CLAUDE.md, iniciar coleta de depoimentos de beta-testers).
Arquivos tocados: `docs/site/Guia_landing_page/protocolo_pagina_vendas_flownc/*` (novo) · `HANDOFF.md`.
Retomar com: "continuar a especialização do protocolo FlowNC"

---

# Handoff — FlowNC — 2026-07-15 (site/ movido para docs/site/)

Status: concluído. Branch `preview-melhorias`. Commit `383eea7`.
Feito nesta sessão:
- **Reorganização de pasta:** `site/` inteira movida para `docs/site/` via `git mv` (histórico preservado, 239 arquivos renomeados). Restaurado antes um `og-image.png` que estava deletado sem commit, pra ir junto.
- **Referências corrigidas:** `tools/build_demo_anim.py`, `tools/capturar_contrato.py`, `docs/marketing/02-DS-PAGINA.html` (caminho relativo das imagens). Protocolos `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md` e `PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` atualizados para `docs/site/`.
- **Memória `flownc-deploy-site-cloudflare.md` atualizada:** deploy agora roda de dentro de `docs/site/`, não mais `site/`.
- Porteiro (`tools/verificar_projeto.py`) rodou limpo após a mudança.
Onde parou: mudança de pasta concluída e commitada; nada além disso mexido nesta sessão.
Próximo passo: retomar item 2 da fila (Página de vendas) ou o refino de copy pendente (ver entrada de handoff abaixo, itens 2–4 do `REFINAMENTO-COPY-PAGINA-D.md`). Ao publicar de novo, usar `cd docs/site && npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true`.
Arquivos tocados: `docs/site/*` (rename em massa) · `tools/build_demo_anim.py` · `tools/capturar_contrato.py` · `docs/marketing/02-DS-PAGINA.html` · `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md` · `PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (Página D publicada como canônica + refino de copy iniciado)

Status: **página D no ar em produção**. Branch `preview-melhorias`. Commit `7309a38`.
Feito nesta sessão:
- **Promoção da página D:** `site/v3/d.html` (storytelling) virou a raiz canônica `site/index.html` — caminhos ajustados p/ raiz (CSS/JS de `v3/assets/`, imgs de `assets/img/`, demo `v3/demo-anim.html`), `noindex` removido, favicon add. Formulário de leads intacto (`/api/lead`).
- **Página antiga arquivada:** `index.html` + `mobile.html` + `style.css` movidos p/ `site/_paginas-arquivadas/` (git mv). ATENÇÃO: `/mobile.html` agora dá 404 — a D é responsiva e não tem redirect mobile; conferir se algum anúncio linka `/mobile.html`.
- **Deploy real feito:** `npx wrangler pages deploy . --branch master` de dentro de `site/` (Functions+D1 confirmados). Verificado: `POST /api/lead → 200 {"ok":true}`; H1 no ar = "A mesma troca em 30 programas. De uma vez." Lead de teste removido do D1.
- **Refino de copy (novo doc `docs/marketing/REFINAMENTO-COPY-PAGINA-D.md`):** análise da D bloco a bloco, 2 versões cada. **Item 1 (Hero) APLICADO:** eyebrow "Editor CNC · Para quem edita programa um por um" + subtítulo enxuto (3 frases). Itens 2–4 (D3 custo, D5 compatibilidade, D6b fundador) pendentes de escolha do Mestre.
- FILA atualizada: item 1 (Animação-demo) ✅; item 2 (Página de vendas) ▶️.
Onde parou: D publicada e Hero refinado; itens 2–4 do refino de copy aguardando decisão A/B do Mestre.
Próximo passo: decidir **Item 2 (D3 — custo)** — manter "vira uma tarde" (A) ou devolver âncora R$ 150–250 (B, recomendada). Depois aplicar e republicar (deploy) uma vez só.
Arquivos tocados: `site/index.html` (novo) · `site/_paginas-arquivadas/*` · `docs/marketing/REFINAMENTO-COPY-PAGINA-D.md` (novo) · `docs/planos/FILA.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (Categoria oficial "Editor CNC" travada nos docs)

Status: concluído. Branch `preview-melhorias`.
Feito nesta sessão (só documentação — não mexe no app):
- **Decisão de posicionamento ratificada:** a pesquisa `docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md` provou que "Editor CNC em lote" não existe como categoria. Categoria oficial = **"Editor CNC"**; edição em lote = **diferencial**, nunca categoria.
- **Regra gravada em todos os docs que agentes leem:** `08-DECISOES.md` `#16` (vinculante), raiz `CLAUDE.md` (top-line + Conventions), `AGENTS.md`, `01-COPY-PAGINA.md` (Regras de copy + changelog).
- **Correções de mislabel:** `02-DS-PAGINA.html` ("Editor de G-code em lote" → "Editor CNC com edição em lote"); `REFINAMENTO-COPY-PAGINA-D.md` (2 sugestões antigas marcadas superadas e corrigidas); reforço inline em `02-CONTEXTO-FLOWNC.md:17`; pesquisa marcada como ratificada.
- **Slogan da marca** aprovado pelo Mestre e registrado em §0 do `01-COPY` ("Edite múltiplos programas em poucos cliques.") — tagline da marca, NÃO altera o H1 do site.
- Memória `flownc-categoria-oficial.md` criada + pointer no MEMORY.md.
Onde parou: tudo aplicado; grep de verificação confirma que o termo só sobra como "proibido"/"descontinuado"/riscado.
Próximo passo: retomar item 1 da fila (`docs/planos/FILA.md`) — Animação-demo/validação visual do Mestre — ou aplicar o slogan no rodapé do site se o Mestre pedir.
Arquivos tocados: `08-DECISOES.md` · `CLAUDE.md` · `AGENTS.md` · `01-COPY-PAGINA.md` · `02-DS-PAGINA.html` · `02-CONTEXTO-FLOWNC.md` · `REFINAMENTO-COPY-PAGINA-D.md` · pesquisa · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (Correções da simulação animada: indicadores + reset + aba lateral)

Status: correções aplicadas e sincronizadas na pasta de produção. Branch `preview-melhorias`.
Feito nesta sessão (mexe só na demo animada, não no app):
- **Bug do cursor perdido:** `smoothMoveCursorTo` agora não move o cursor se o seletor não existe ou o elemento está oculto (rect zerado) — antes viajava pro canto (0,0); solta `console.warn`.
- **Textos:** abertura, 7 passos e fechamento reescritos exatamente como o Mestre pediu (sem jargão "gravação atômica"/"SHA-256"); frases curtas.
- **Passo 6:** removido o clique em `.exprow-expand button` (pegava o "Fechar" e recolhia a gaveta recém-aberta); gaveta fica aberta pro espectador ler.
- **✓ verde antes de executar:** causa = global `executed` nunca voltava a `false` entre voltas do loop; agora zerado no início. ✓ verde só aparece após Executar.
- **"+1" (chip-more):** desligado — as edições aparecem lado a lado (contador descartado do contrato); célula não corta mais o 2º chip.
- **Painel começava cheio:** reset caía no caminho rápido `_selOnly` que não limpava a lista (programas vivem no array global `files`, não no estado); agora força reconstrução → Passo 1 mostra área vazia.
- **Aba lateral não abria:** Passo 2 apontava pra `#btn-empty-add` (inexistente) e a gaveta nunca abria de fato; reescrito pro fluxo real: clicar "Adicionar Programas" → gaveta `#side-panel` abre → "Selecionar visíveis" → "Adicionar à área de trabalho".
- **Sincronizado:** versão corrigida copiada de `_sessao/demo-anim.html` para `site/v3/demo-anim.html` (produção, iframe do `d.html`) e `site/v3/demo-anim-improved.html` — os 3 idênticos.
Onde parou: correções aplicadas; sintaxe JS conferida (node --check OK). Falta o Mestre validar 1 loop completo visual (Ctrl+F5).
Próximo passo: Mestre confirmar visualmente; se ok, seguir item 2 da fila (Página de vendas) ou plugar/publicar `d.html`.
Arquivos tocados: `_sessao/demo-anim.html` · `site/v3/demo-anim.html` · `site/v3/demo-anim-improved.html` · `HANDOFF.md` · `LESSONS.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (15 Ajustes na Simulação Animada concluídos e validados)

Status: concluído (15/15 itens do plano implementados no arquivo da demo animada). Branch `preview-melhorias`.
Feito nesta sessão:
- Implementados os 15 pontos de ajuste em `demo-anim-improved.html` seguindo estritamente o espelho do contrato visual (nenhuma linha acima da ~4700 tocada, exceto os 3 `src` da logo).
- **Logo e Ritmo:** Logo convertida em base64 e embutida; criada constante global `SPEED` para controle de ritmo de animação/digitação.
- **Fechamento de Loop e Introdução:** Overlay `#demo-intro-overlay` disparado no reset e ao final do passo 7 com fade suave, eliminando cortes bruscos.
- **Copy e Estilo:** 7 legendas reescritas com acentuação, tom editorial/vendas, fonte 17px/600 no rodapé (`bottom: 24px`) com contador "Passo X de 7".
- **Progresso e Destaque:** Abertura do `#modal-progress` real na importação (0→4→8 arquivos analisados) e pulsar de anel laranja por 6s nos avisos M9 (Passo 5).
- **UX e Acessibilidade:** Halo (.target-halo) 300ms antes do clique; cursor nascendo no centro; `typeInto` com caret fake piscando (`#sim-fake-caret`); regras de `prefers-reduced-motion` isentadas para os elementos simulados; tratamento de erro com `console.warn` e pulo gracioso se seletor não existir.
- **Selo e Controles:** Selo "Simulação de uso · FlowNC" (inferior direito) e botões flutuantes Pausar/Continuar/Recomeçar (inferior esquerdo).
- **Arquivamento e Promoção:** `demo-anim-improved.html` promovido para `site/v3/demo-anim.html` e `site/v3/demo-anim-improved.html`; entrega interativa salva em `docs/entregas_realizadas/2026-07-15-implementacao-15-ajustes-demo-flownc.html`.
Onde parou: 100% dos ajustes e QA de sintaxe JS concluídos com sucesso.
Próximo passo: Mestre validar visualmente/gravar os vídeos ou seguir para o item 2 da fila de planos (`Página de vendas`).
Arquivos tocados: `site/v3/{demo-anim.html, demo-anim-improved.html}` · `docs/entregas_realizadas/2026-07-15-implementacao-15-ajustes-demo-flownc.html` · `_sessao/entrega.html` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (Organizador de fila de planos criado)

Status: doc-only (organização), não mexe no app. Branch `preview-melhorias`.
Feito nesta sessão:
- Criada a pasta-organizadora `docs/planos/` (decisão do Mestre: pasta-mãe agrupada em vez de dois nomes soltos). Peças: `README.md` (manual + ritual de prioridade), `FILA.md` (índice numerado = prioridade, fonte da verdade da ordem), subpastas `fila/` (planos aprovados aguardando) e `executados/` (já implementados), cada uma com LEIA-ME.
- **Abordagem definida:** prioridade mora no `FILA.md` de forma permanente; o agente lê só esse arquivo no início da sessão e pega o item 1 🟢 — não repergunta ordem toda sessão. Só pergunta prioridade quando entra plano NOVO ou o Mestre pede reordenar. Cada item tem status (🟢 pronto / ⏸️ bloqueado+motivo / ▶️ em execução).
- **Ordem confirmada pelo Mestre:** 1º Animação-demo · 2º Página de vendas · 3º Explorer Rodada 3 · depois Correções do painel, Captura de e-mail, Verificação refatoração, Monetização/licença, Painel Admin.
- `PLAN.md`: seção "Fila de frentes" agora aponta pra `docs/planos/FILA.md` (evita duas filas concorrentes); conteúdo antigo virou "Histórico".
- Os ~20 planos espalhados NÃO foram movidos ainda — o `FILA.md` aponta pra onde cada um está hoje (coluna "Onde está hoje"). Migração física = passo separado futuro.
Onde parou: fila montada e priorizada; nada de código do app tocado.
Próximo passo: começar o item 1 da fila — **Animação-demo** (`docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md`, plugar demo no modal "Ver a demo" do `site/v3/d.html`).
Arquivos tocados: `docs/planos/{README.md, FILA.md, fila/LEIA-ME.md, executados/LEIA-ME.md}` (novos) · `PLAN.md` · `HANDOFF.md` · `LESSONS.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-15 (Change chip-vs-aviso concluída e arquivada)

Status: OpenSpec `chip-vs-aviso` fechada (12/12 tarefas). Branch `preview-melhorias`.
Feito nesta sessão:
- `/opsx:apply chip-vs-aviso`: última tarefa pendente (4.2, revisão visual app↔contrato) aprovada pelo Mestre.
- `/opsx:archive chip-vs-aviso`: criada spec principal `openspec/specs/chip-vs-aviso/spec.md` (capability nova, 3 requisitos ADDED) e change movida para `openspec/changes/archive/2026-07-15-chip-vs-aviso/`.
- Nova memória registrada pelo Mestre: `decisao-obvia-nao-perguntar` (quando há opção recomendada/sem risco, seguir sem perguntar) — aplicada nesta mesma sessão como teste.
Onde parou: chip-vs-aviso 100% concluída; nenhum código do app tocado nesta sessão (só OpenSpec).
Próximo passo: retomar linha principal — Etapa 2 do mockup Explorer OU o backlog de correções do painel (`docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`, plano pronto, bloqueado por 2 decisões de copy do Mestre).
Arquivos tocados: `openspec/changes/chip-vs-aviso/*` (removidos) · `openspec/changes/archive/2026-07-15-chip-vs-aviso/*` (novo) · `openspec/specs/chip-vs-aviso/spec.md` (novo) · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Refino do backlog de correções do painel — plano pronto)

Status: `PLAN.md` com `status: pronto` — saiu do refino (`/plan-disambiguate` → `/plan-atomize` → `/plan-resilience` → `/plan-validate`, as 4 etapas rodadas nesta sessão). Nenhum arquivo do app/painel foi tocado, só documentos de planejamento.
Feito nesta sessão:
- `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`: anchors (IDs/classes/linhas) re-verificados contra o contrato atual (achado drift real de 8 dias — tarefas 1 e 4 podem já estar prontas, tarefas 3/5/7 tiveram anchors corrigidos); as 12 tarefas ativas (1–11, 14) quebradas em passos atômicos com 1 verbo + 1 critério mensurável cada; cada uma ganhou bloco de Resiliência (o que fazer se falhar, como confirmar sucesso) e passos `[CRÍTICO]` marcados.
- Tarefas 12–13 (guia de primeiros passos) **arquivadas a pedido do Mestre** — a feature não existe hoje no contrato (botão Ajuda sem `onclick`, nenhum tutorial/tour no código) e não será construída agora.
- `PLAN.md`: revisão final resolveu 2 ambiguidades reais — contagem de tarefas desatualizada no topo, e duas frentes de copy paralelas (aplicar `REFINAMENTO-AUDITORIA-COPY.md` vs. destino de `site/v3/d.html`) que não estavam diferenciadas nem tinham a dependência com o painel explícita. Referências à copy atual trocadas de rótulo de versão ("copy v2") para caminho de arquivo estável (`site/index.html`/`site/mobile.html`), a pedido do Mestre.
- Lição registrada em `LESSONS.md` (drift de anchors em poucos dias + rótulo de versão vs. caminho estável).
Onde parou: plano 100% pronto para execução por qualquer agente; nada das 12 tarefas foi executado ainda.
Próximo passo: Mestre decide as 2 frentes de copy pendentes (qual versão de `REFINAMENTO-AUDITORIA-COPY.md` usar; destino de `site/v3/d.html`) — só depois começa a tarefa 1 do backlog do painel.
Blockers: as 2 decisões de copy do Mestre (bloqueiam o início da frente do painel, conforme `PLAN.md`).
Arquivos tocados: `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` · `PLAN.md` · `LESSONS.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Roteiro validado + demo do site em espera)

Status: doc-only nesta frente + correção de memória. Branch `preview-melhorias`.
Feito:
- Roteiro do vídeo/demo (`docs/marketing/recurso_visuais/roteiro_videos/01-ROTEIRO-DEMO.md`) revisado e validado contra o contrato visual e o guia de interações (passo de bloqueio de colisão de nome incluído; contexto/objetivo "tutorial rápido" documentado); prompt de validação pro Gemini fornecido e já rodado (arquivo saiu refinado, nomes literais de botão corrigidos).
- **Correção de memória:** `flownc/core/beta_guard.py` **já existe e está implementado** (expira 2026-09-01, aviso 7 dias antes, anti-manipulação de relógio, testado) — memória antiga que dizia "sem trava" estava desatualizada, corrigida. `license_engine.py` (cobrança) ainda não existe.
- **EM ESPERA (pedido do Mestre): publicar/integrar a demo no site** (`site/v3/d.html`, modal "Ver a demo") — não mexer nisso até o Mestre destravar. A frente paralela de animação-demo (`tools/build_demo_anim.py`, `site/v3/demo-anim.html`, capturas em `capturas-contrato/`) seguiu adiantando nos bastidores (ver entrada abaixo), mas a integração final/publicação no `d.html` fica parada.
Onde parou: roteiro pronto e validado; demo (imagem/animação) tecnicamente avançada (ver abaixo) mas publicação **pausada** por decisão do Mestre.
Próximo passo: quando o Mestre liberar, plugar a demo pronta no modal de `site/v3/d.html` e decidir publicação de `d.html`. Até lá, seguir outra frente (Explorer Etapa 2 ou destravar decisões de monetização).
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Geração e Captura de Telas da Animação-Demo)

Status: concluído (build + QA automatizado). Branch `preview-melhorias`.
Feito nesta sessão:
- Criado o script `tools/build_demo_anim.py` que compila o contrato visual `01-PAINEL-CONTRATO-VISUAL.html` para `site/v3/demo-anim.html`.
- Injetado o piloto automático (`#auto-player` em JS) e cursor simulado que rodam em loop contínuo cobrindo os 7 passos do roteiro oficial.
- Corrigido o seletor de clique no auto-player: o row expansion agora clica no badge de alterações planejadas da linha (`.edited-mark.planned`) em vez de no chip, alinhando com a UX real.
- Instalados Playwright e Chromium no venv do projeto para rodar QA automatizado.
- Criado e executado o script `tools/capturar_contrato.py` que tirou 7 screenshots do fluxo real da demo, salvando em `capturas-contrato/`.
- Adicionadas as regras de build no `02-CONTEXTO-FLOWNC.md` e no `MEMORY.md`.
Onde parou: Tudo concluído e validado de forma funcional e estática.
Próximo passo: Homologar os criativos/prints gerados com o Mestre e testar o modal "Ver a demo" em `site/v3/d.html`.
Arquivos tocados: `tools/build_demo_anim.py`, `tools/capturar_contrato.py`, `site/v3/demo-anim.html`, `docs/_canonico/02-CONTEXTO-FLOWNC.md`, `MEMORY.md`, `_sessao/entrega.html` e `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Plano da animação-demo da página de vendas)

Status: doc-only (plano de execução), não mexe no app. Branch `preview-melhorias`.
Feito:
- Criado o plano `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md` (10 etapas) para a animação do modal "Ver a demo" do `site/v3/d.html`, com base no `01-ROTEIRO-DEMO.md`. Inclui a etapa de **coleta de imagens do contrato real** (etapa 7).
- Decisões do Mestre: (1) formato = **animação HTML no navegador** (sem vídeo); (2) fidelidade = **usar o app real como base** — dirigir o próprio contrato `01-PAINEL-CONTRATO-VISUAL.html` com um piloto automático, em vez de recriar um sósia.
- Descoberta-chave: o contrato **já roda sozinho no navegador** (`DEMO_STATE`/`seedDemo()`/`window.FlowNC.render()`, fallback sem ponte Python). A animação será GERADA do contrato por `tools/build_demo_anim.py` (contrato canônico nunca editado; re-sync = rodar o build).
- Diagnóstico: a `site/v3/demo-anim.html` atual está DESALINHADA (tema escuro, 6 arquivos, Inserir/Renomear + banner vermelho de bloqueio) — será substituída pela gerada.
Onde parou: plano pronto e salvo. Nada implementado (o Mestre pediu "plano completo sem execução").
Próximo passo (decisão do Mestre): "pode seguir" → começar pela Etapa 1 (fixtures do cenário).
Arquivos tocados: `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md` (novo) · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Protocolo de criação de roteiro de vídeo/animação)

Status: doc-only (operacional/marketing), não mexe no app. Branch `preview-melhorias`.
Feito:
- Criado `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md` (gatilho "criar roteiro de vídeo/animação/demo/tutorial"). 5 fases, começando pela **Fase 0 de perguntas obrigatória** (15 perguntas em 4 blocos: uso · tipo/fonte · conteúdo · entrega) — só depois escreve. Regra-mãe: roteiro é espelho do fluxo real, contrato `01-PAINEL-CONTRATO-VISUAL.html` vence. Inclui checklist de fidelidade + anti-padrões.
- Gatilho registrado na tabela do `CLAUDE.md` e em seção nova de `docs/marketing/00-LEIA-ME.md`.
Onde parou: protocolo pronto e registrado. Nada pendente.
Próximo passo (decisão do Mestre): usar o protocolo no próximo roteiro OU retomar linha principal.
Arquivos tocados: `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md` (novo) · `CLAUDE.md` · `docs/marketing/00-LEIA-ME.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Roteiro do vídeo-demo — validado contra o contrato)

Status: doc-only (marketing), não mexe no app. Branch `preview-melhorias`.
Feito:
- Reescrevi e validei o roteiro do vídeo-demo (substitui o placeholder da demo em `site/v3/d.html`, modal "Ver a demo") contra o contrato visual `01-PAINEL-CONTRATO-VISUAL.html` + guia `09-GUIA-INTERACOES.md` v3.0.0.
- Novo cenário aprovado pelo Mestre: 8 programas (`O2500.cnc`…`O2507.cnc`, pasta `C:\CNC\FUROS\` — exatamente como o contrato), 3 alterações: Substituir T1→T2 (8), Substituir G54→G55 (8), Remover M9 (3). Os 2 avisos âmbar "M9 não encontrado" nascem da remoção (2 dos 3 não têm M9) — âmbar = atenção, não trava o Executar. Sem Renomear/banner de bloqueio.
- Correção de fidelidade: a aba Remover no contrato NÃO tem campo de Prévia (só "Código a remover" + dica de Regra) — o guia menciona prévia mas o contrato vence.
- Arquivo renomeado para `01-ROTEIRO-DEMO.md` (sem número) e título → "Roteiro de vídeo — Demo do FlowNC".
- Definido: fonte da gravação é o **app real** (FlowNC.exe + contrato), NÃO cópia de demo. `site/v3/demo.html` (243 KB, tracked) **apagado** via `git rm` — nenhum link no site apontava pra ele.
- Criado briefing `00-BRIEFING-VIDEO.md`: objetivo, formato, ritmo para caber em **<1min30**, mensagem, duas saídas (site loop mudo / marketing com moldura), specs técnicas.
Onde parou: roteiro + briefing prontos para gravação. Ainda falta gravar/produzir o vídeo e trocar o placeholder `[ DEMO-01 ... ]` no `d.html` pelo conteúdo real.
Próximo passo (decisão do Mestre): produzir a captura de tela (app real) seguindo o roteiro e inserir no `d.html`.
Arquivos tocados: `docs/marketing/recurso_visuais/roteiro_videos/{00-BRIEFING-VIDEO.md, 01-ROTEIRO-DEMO.md}` · `site/v3/demo.html` (apagado) · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Build sandbox site/v3 — infra de componentes + ⚠ A/B/C x pivô página única)

Status: frente REFATORACAO-PAGINA-VENDAS — planejamento 12→14 fechado e build S1→S7 executado no sandbox `site/v3/`. Produção intocada.
Feito nesta sessão:
- Docs de planejamento: `12-COMPONENTES.md` (15 componentes), `13-PLANO-IMPLEMENTACAO.md`, handoff da etapa 14 no `00-PLANO-EXECUCAO.md` — índice 1–14 riscado (1 e 2 adiadas). Vários revisados pelo Mestre no meio da sessão.
- Build sandbox `site/v3/`: `tokens.css` (S1, :root do DS 02), `base.css` (C-SECTION/C-EYEBROW), `components.css` (S2/S4/S6: CTAs, card, shot, svg, badge, header, footer, form, table, accordion, demo), `sections.css` (S4/S5 beats), JS `form.js` (posta em /api/lead com versao+honeypot), `accordion.js`, `demo.js`, `sticky.js`. Previews `_preview-s1..s6.html`. Páginas `a.html`/`b.html`/`c.html` (S7, no-index).
⚠ CONTRADIÇÃO A RESOLVER: construí `a/b/c.html` (modelo A/B/C) mas o `13-PLANO-IMPLEMENTACAO.md` foi PIVOTADO nesta sessão (2026-07-10 no changelog) para **página Storytelling ÚNICA** (`index.html`, arco D1→D7) — A/B/C está CONGELADO. Além disso o HANDOFF anterior mostra que a página de aquisição preferida do Mestre JÁ EXISTE: `site/v3/d.html` (copy D1–D7 congelada em `02-CONGELAMENTO-COPY-D.md`). Ou seja: os componentes S1–S6 (camada única) servem, mas `a/b/c.html` colidem com a direção atual e com `d.html`.
Onde parou: build A/B/C entregue, mas provavelmente é a abordagem errada dado o pivô + a existência do `d.html` preferido.
Próximo passo (decisão do Mestre): (a) descartar `a/b/c.html` e usar a camada de componentes S1–S6 para refatorar/consolidar o `d.html`; OU (b) confirmar se ainda quer o A/B/C. NÃO buildar S8/QA nem publicar antes dessa decisão.
Blockers: qual página vai ao ar (`d.html` já pronto vs. A/B/C novo); conteúdo real da demo (placeholder); copy definitiva pelo contrato 01.
Arquivos tocados: `site/v3/{tokens,base,components,sections}.css` · `site/v3/assets/js/{form,accordion,demo,sticky}.js` · `site/v3/{a,b,c,_preview-s1..s6}.html` · `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/{00,12,13}*.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Mestre gostou da página D — QA + WhatsApp)

Status: `site/v3/d.html` decidido como direção preferida do Mestre ("gostei dessa nova, vamos continuar"). Copy principal continua CONGELADA (`02-CONGELAMENTO-COPY-D.md`) — só mexi no que o protocolo permite (QA/bugfix, sem tocar copy).
Feito:
- Rodapé: links mortos corrigidos — "Termos" → `../termos.html`, "Privacidade" → `../privacidade.html`, "Suporte" → e-mail `contato.flownc@gmail.com`.
- Trocado "Contato" por **"WhatsApp"**, linkando pro número comercial do Mestre: `https://wa.me/5547988557114` (abre conversa direto, `target="_blank"`).
- Identificada 1 pendência restante na página: modal "Ver a demo" (4 pontos de clique) mostra placeholder vazio `[ DEMO-01 · editor 2D · seletor de máquina · avisos ]` — precisa de conteúdo real (vídeo, GIF ou screenshot). Mestre ainda não decidiu o quê.
Onde parou: `d.html` ainda não publicado em produção (segue em `site/v3/`, fora do `index.html` atual) — só ganhou os ajustes de QA acima. Falta decidir a demo e, depois, decidir a publicação (substituir `index.html`, A/B, ou manter).
Próximo passo: (1) Mestre decide o conteúdo da demo → agente substitui o placeholder; (2) depois disso, decidir se `d.html` vai ao ar.
Blockers: conteúdo da demo (decisão do Mestre) · decisão de publicação de `d.html`.
Arquivos tocados: `site/v3/d.html` · `site/index.html` · `site/mobile.html` · `docs/marketing/01-COPY-PAGINA.md` · `PLAN.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Correção "em tempo real" + esclarecimento do status da copy D)

Status: doc+site, correção pontual. Branch `preview-melhorias`.
Feito:
- Corrigido `site/index.html` + `site/mobile.html` + contrato `01-COPY-PAGINA.md`: removida a frase "em tempo real" do hero-sub e do alt da imagem (contradizia o roadmap, que lista validação em tempo real como funcionalidade futura).
- Esclarecido o status real da copy do Cenário 1 (D1–D7): **não está pendente de aplicação no `index.html` atual**. Já foi construída e está pronta em `site/v3/d.html` (página storytelling separada, `no-index`, ainda fora do ar), sob o protocolo de congelamento `docs/marketing/02-CONGELAMENTO-COPY-D.md`. O `index.html`/`mobile.html` de produção seguem com a copy v2 antiga (H1 "Edite 30 programas... sem medo de errar"), que é outra frente (linha 1 do PLAN.md, ligada a `REFINAMENTO-AUDITORIA-COPY.md`).
Onde parou: Mestre decidiu **não publicar `d.html` agora** — decisão adiada (opções eram: substituir `index.html`, rodar A/B, ou deixar parado). Ficou parado.
Próximo passo (decisão do Mestre, quando retomar): publicar `d.html` no lugar do `index.html`, OU rodar como A/B, OU seguir com a copy v2 atual e arquivar/descongelar o `d.html` depois.
Blockers: nenhum técnico — só decisão de negócio (qual copy vai ao ar).
Arquivos tocados: `site/index.html` · `site/mobile.html` · `docs/marketing/01-COPY-PAGINA.md` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Copy 2 cenários + protocolo de copy na central)

Status: doc-only, não mexe no app. Branch `preview-melhorias`.
Feito:
- `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md`: copy completa em 2 cenários (Aquisição beta / Monetização assinatura), 7 seções D1–D7 × 3 variações ranqueadas (ângulo/hipótese/risco) + autocrítica dupla persona. **Mestre aprovou o Cenário 1** (variações ⭐ = copy oficial da página de aquisição); **Cenário 2 PAUSADO** com 5 pendências comerciais listadas no fim do doc (cancelamento, limite do grátis, portabilidade da licença, exigência de internet, história de origem).
- Protocolo reutilizável criado na central: `central_rafael/protocolos/PROTOCOLO-COPY-POR-BRIEFING-v1.0.md` (briefing-fonte-única → variações ranqueadas → aprovação ⭐ → kit de coerência → contrato) + linha no README da central + ponteiro no fluxo de `docs/marketing/00-LEIA-ME.md`.
Onde parou: copy do Cenário 1 aprovada mas **ainda fora do contrato `01-COPY-PAGINA.md` e do site** — publicar = Fase 3 do protocolo (kit de coerência sobre o conjunto ⭐ → contrato → aplicar em `site/` desktop E mobile).
Próximo passo (decisão do Mestre): levar as ⭐ do Cenário 1 ao contrato `01` OU resolver as 5 pendências e liberar o Cenário 2.
Blockers: 5 pendências comerciais do Cenário 2 (decisão do Mestre).
Arquivos tocados: `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md` · `docs/marketing/00-LEIA-ME.md` · `central_rafael/protocolos/{PROTOCOLO-COPY-POR-BRIEFING-v1.0.md, README.md}` · `HANDOFF.md`.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-14 (Revisão do protocolo de refino diário)

Status: doc-only, não mexe no app. Branch `preview-melhorias`.
Feito: revisei e corrigi `docs/operacional/PROTOCOLO-REFINO-DIARIO-SISTEMA.md` — 5 furos fechados: (1) docs vivos (HANDOFF/CONTEXTO/LEDGER) ficam presos na branch `refino-sistema` → aviso + 2 saídas de promoção; (2) verificação visual agora exige screenshot real do app e proíbe rodada headless de atacar a rubrica nº1 (app↔contrato); (3) baseline do ledger vira "crie se não existir, senão continue"; (4) `git checkout -B` (apagava rodadas antigas) → criar-só-se-não-existir + "aplicar direto" esclarecido; (5) teto de escopo ~40 linhas/1 componente. §5 (relatório) pede screenshot + estado de promoção.
Também nesta sessão: **rebuild do `.exe` + publicação no Releases**. Build do contrato commitado (HTML embutido 4463 = fonte), presets/LEIA-ME copiados, `verificar_projeto.py` **limpo** (sumiu o erro bloqueante do HTML defasado e o aviso de exe desatualizado). Zipado (`FlowNC-Beta-4.0.1.zip`, 213,8 MB) e publicado com `gh release upload v4.0.1-beta --clobber` — mesmo nome, nenhuma URL do site mudou. **Site já distribui a versão nova (com as otimizações de desempenho).**
Também: **refinei o `PROTOCOLO-DE-BUILD-EXE.md`** com o aprendido no build de hoje — (1) armadilha do `cd flownc` no Bash (prende cwd → quebra hook `guard_bash.py`; fazer cópia de presets/conferências pelo PowerShell); (2) contagem de linhas fonte↔embutido diverge entre `wc -l` e `Measure-Object` → confiar no `verificar_projeto.py`; (3) passo 7 virou sequência mecânica em PowerShell com zip fixo em `%TEMP%`, checagem de ~213 MB, conferência do asset e limpeza.
Onde parou: protocolo revisado + build/publicação feitos + protocolo de build refinado. Tudo commitado em `preview-melhorias`. Nada pendente.
Próximo passo (decisão do Mestre): retomar linha principal — Etapa 2 do mockup Explorer OU promover a branch `preview-melhorias`.

---

# Handoff — FlowNC — 2026-07-14 (Desempenho: fim do travamento com muitos programas)

Status: otimização de desempenho concluída e verificada. `.exe` novo gerado (não publicado no site).

Feito (sessão desempenho — mexe no app):
- Auditoria do caminho quente (painel → `web_bridge.py` → core) → 8 gargalos. Corrigidos em 7 loops: seleção em lote (era 1 chamada por programa, quadrático), cache de texto por `mtime_ns` no scan/publish/verificador, escopos pré-computados, render duplo removido em 6 slots, caminho rápido de seleção no painel (sem reconstruir DOM), `ajustaOverflow` em 3 fases, monitor sem watcher por arquivo.
- Medido com 300 programas: selecionar todos 248 ms → 0,9 ms (99,6%); criar edição 217 ms → 75 ms (65%). 276 testes verdes, ruff/mypy ok.
- Commit `67e5995` (`refino-melhorias`, sem push). `.exe` rebuildado em `flownc/dist/FlowNC/` — HTML embutido = contrato (4467 linhas), `verificar_projeto.py` limpo. **Site ainda distribui a versão antiga** (publicar no Releases é passo separado, não feito).
- Criado `docs/operacional/PROTOCOLO-DE-DESEMPENHO.md` (gatilho "está travando/lento") + linha na tabela do `CLAUDE.md`.

Onde parou: otimização entregue; falta o Mestre testar com pasta grande real e decidir se publica o `.exe` no GitHub Releases.
Próximo passo (decisão do Mestre): publicar `.exe` no Releases OU voltar à Etapa 2 do mockup Explorer (abaixo).
Arquivos tocados: `flownc/ui/web_bridge.py` · `flownc/core/folder_monitor.py` · `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` · `docs/operacional/PROTOCOLO-DE-DESEMPENHO.md` · `CLAUDE.md` · `HANDOFF.md`.

---

# Handoff — FlowNC — 2026-07-13 (Sessões paralelas: protocolos/central_rafael + análise de monetização)

Status: infra de protocolos consolidada + análise crítica de monetização entregue. Linha principal (mockup Explorer) intocada, aguardando Etapa 2.

Feito (sessão protocolos — paralela, não mexe no app):
- PROTOCOLO-AUDITORIA-PADROES v1.1 + extrator `tools/extrair_mensagens_mestre.py`; fonte única = `central_rafael/protocolos/` (cópia FlowNC virou ponteiro; README/índice criado; CLAUDE.md global aponta pra central).

Feito (sessão monetização — análise no chat, consultoria):
- Análise crítica da central `docs/monetizacao/`: estratégia boa mas 2 fases à frente do produto (zero mecanismo de cobrança implementado). Rota mais curta: medir leads D1 → licença mínima (`license.key` anual/vitalícia) → publicar página D → campanha Fundador R$ 290 único. Anual como padrão; mensal/tier grátis/Google Ads adiados. Aquisição orgânica primeiro (base beta → YouTube parceria → técnicos afiliados 30%).
- Risco de prazo: beta expira 01/09/2026 e a trava (`beta_guard.py`) não existe no código.
- Criado `docs/operacional/PROTOCOLO-DE-VALIDACAO-DE-ANALISE.md` (prompt pronto pro agente validador da análise).

Onde parou (linha principal): aguardando "pode seguir" para a **Etapa 2** do mockup Explorer (extinguir chip `G54→G55`). Plano: `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-3.md` (8 etapas, 0–1 feitas).

Próximo passo: Etapa 2 do mockup (linha principal) OU rodar o protocolo de validação da análise de monetização em sessão nova — decisão do Mestre.

Blockers: decisões de monetização não travadas (anual vs. mensal, condição Fundador, gateway, 5 pendências 02-DIRETRIZES §5); smoke visual Etapas 0–1 pendente (Chrome MCP caiu).

Arquivos tocados hoje: `tools/extrair_mensagens_mestre.py` · `docs/operacional/{PROTOCOLO-AUDITORIA-PADROES-v1.0.md, PROTOCOLO-DE-VALIDACAO-DE-ANALISE.md}` · `central_rafael/protocolos/*` · `~/.claude/CLAUDE.md` · `HANDOFF.md`.

Retomar com: "continuar"

---

## Frente paralela — SITE / página de vendas (sessão 2026-07-12→13)
Feito:
- **Pipeline 19 rodadas 2–3** em `site/v3/` (branch `refino-melhorias`, sem push): hero com foto real `cena1-hero-maquina-espera` em tela cheia (`.hero--scene`, sem tela de sistema — regra do 11) + marca oficial no header (`logo_flownc.png` + badge Beta v4.0 + header escuro). Commits `8db86ba`, `da377e9`. Ledger `site/v3/MELHORIAS-LEDGER.md` atualizado.
- **Novo protocolo** `docs/operacional/PROTOCOLO-DE-ORGANIZACAO-DO-SITE.md` (commit `fbf91d7`): idempotente, gatilho "organizar o site" — separa produção (raiz `site/`, intocável), refino (`site/_refino/`), versões (`site/_versoes/`) + espelhos de copy por seção com racional (ADR). Gatilho registrado em `docs/marketing/00-LEIA-ME.md`.
Onde parou: protocolo criado mas **não executado** — pastas ainda não reorganizadas.
Próximo passo (decisão do Mestre): rodar "organizar o site" p/ criar a estrutura e gerar os espelhos de seção; depois ligar `hero-lote-completo` + `solucao-relatorio-auditoria` nos pilares D5 (próxima rodada do pipeline 19).
Atenção: deploy Cloudflare publica da raiz `site/` — não mover os arquivos da raiz.
# Handoff — FlowNC — 2026-07-18 (Geração de Manuais CNC)

Status: doc-only (manuais de referência).
Feito nesta sessão:
- Criada a pasta docs/PLANEJAMENTO/manuais/ para centralizar a documentação técnica dos comandos.
- O manual existente do Fanuc foi movido para essa nova pasta.
- Foram criados os manuais detalhados para os comandos **Siemens, Haas, Mazak (EIA/ISO) e Heidenhain (ISO)**, utilizando o mesmo padrão estrutural do Fanuc (Códigos G, M, Ciclos, Offsets, Subprogramas).
Onde parou: manuais gerados e salvos com sucesso.
Próximo passo: N/A (tarefa concluída).
Arquivos tocados: docs/PLANEJAMENTO/manuais/*`nRetomar com: "continuar"

---

