# Plano de Otimização de Processos e Protocolos — FlowNC

> Criado: 2026-07-03 · Status: **planejado — NÃO executar sem o Mestre priorizar.**
> Base: `ANALISE-PADROES-DE-TRABALHO-2026-07-03.md` (padrões das 20 sessões) cruzada com a estrutura atual do sistema (CLAUDE.md + 7 protocolos operacionais + PLAN/HANDOFF/LESSONS + docs/PLANEJAMENTO + contrato 01 como UI real + suíte de 250 testes + build PyInstaller).
> Formato: cada item tem problema observado → mudança proposta → onde mexer → esforço (P=pequeno, M=médio).

## Diagnóstico da estrutura atual (resumo)

O processo já é maduro: contrato visual único, DS espelhado, protocolos com gatilho e orçamento de tokens, porteiro de build, handoff entre sessões. Os pontos fracos que a análise + esta sessão evidenciam: (a) **regressão de funcionalidades aprovadas** ainda depende da memória do agente (a perda das cores no CodeMirror provou); (b) o projeto agora tem **duas frentes vivas** (produto e lançamento) mas o PLAN.md só enxerga uma; (c) a pasta PLANEJAMENTO cresce sem índice; (d) verificações visuais dependem de sessão de QA pesada mesmo para checagens pontuais; (e) regras que o Mestre repete continuam implícitas fora do relatório.

## Itens do plano (ordem de prioridade)

### 1. Adotar as "Regras adicionais do Mestre" no CLAUDE.md (P — maior retorno)
- **Problema:** as 8 regras do bloco §6 da análise (anti-regressão, entregável=arquivo, decisão técnica sozinho, pausa por etapa, referências explícitas, voz pela intenção, prompt da próxima sessão, correção→protocolo) estão num doc de planejamento, onde nenhuma sessão futura as lê automaticamente.
- **Mudança:** colar o bloco §6 no `CLAUDE.md` do projeto (seção própria "Regras do Mestre"), sem alterar o resto.
- **Onde:** `CLAUDE.md` (raiz). Depois disso, a análise vira referência e pode ser arquivada.

### 2. Protocolo Anti-Regressão com inventário de funcionalidades (M — ataca a falha nº 1)
- **Problema:** "aprovado é patrimônio" depende de memória. A troca para CodeMirror perdeu as cores; a biblioteca editável já havia sido perdida em port anterior. Não existe lista canônica do que o app FAZ.
- **Mudança:** criar `docs/_canonico/10-INVENTARIO-FUNCIONALIDADES.md` — lista enxuta, por área (Lote, Editor 2D, Importador, Verificação, geral), de cada funcionalidade aprovada (1 linha cada + como conferir em 10s). Regra de uso: **antes de refatorar/trocar tecnologia/buildar**, abrir o inventário da área afetada e confirmar item a item; ao aprovar função nova, acrescentar a linha no mesmo commit.
- **Onde:** doc novo + 1 parágrafo no CLAUDE.md (gatilho: qualquer refatoração/troca de tecnologia/build) + item no porteiro `tools/verificar_projeto.py` (aviso se o inventário não foi tocado num commit que mexe em `flownc/ui/` — opcional, fase 2).

### 3. Smoke visual barato e reutilizável (P — já provado nesta sessão)
- **Problema:** conferir uma mudança visual/JS do contrato exige ou o QA completo (pesado) ou olho humano. Nesta sessão, um script headless de QWebEngine validou cores do editor e o banner novo em segundos.
- **Mudança:** promover o script do scratchpad a ferramenta oficial `flownc/tools/smoke_ui.py`: abre o contrato no QWebEngine, executa checagens declaradas (elemento existe? cor aplicada? banner aparece/some?) e imprime JSON. Cada mudança visual nova acrescenta 1–3 checagens.
- **Onde:** `flownc/tools/` + 2 linhas no protocolo de revisão visual ("rodar smoke_ui antes da inspeção manual").

### 4. PLAN.md com duas frentes (P)
- **Problema:** o PLAN.md aponta só para a refatoração do painel (concluída na Fase 1); a frente de **lançamento** (beta → página de vendas → painel admin) vive espalhada em 4 docs de PLANEJAMENTO sem um trilho único — risco de "dois planos vivos" (lição de 30/06).
- **Mudança:** reescrever o PLAN.md com: Frente A — Produto (validação/EXE/Gate 7) e Frente B — Lançamento (ordem: trava de expiração → assets → mockups das páginas → aprovação → site+D1 → publicação → painel v2), cada passo apontando para seu doc-fonte.
- **Onde:** `PLAN.md` (raiz).

### 5. Índice da pasta PLANEJAMENTO (P)
- **Problema:** 7+ documentos sem mapa; agente novo não sabe o que é ativo, ideia ou histórico.
- **Mudança:** criar `docs/PLANEJAMENTO/00-INDICE.md`: tabela nome → tipo (plano ativo / ideia / análise / pesquisa) → status → "remover até". Regra: todo doc novo na pasta entra no índice no mesmo commit.
- **Onde:** doc novo + 1 linha no CLAUDE.md (estrutura).

### 6. Fim de sessão entrega o prompt da próxima (P)
- **Problema:** expectativa recorrente do Mestre (§3.6 e §4 da análise) ainda não está no protocolo de fim de sessão do CLAUDE.md.
- **Mudança:** acrescentar passo 7 ao protocolo: "gerar o prompt de retomada (1–3 linhas, com o gatilho/protocolo certo) no fim do HANDOFF.md".
- **Onde:** `CLAUDE.md` (protocolo fim de sessão) + template do HANDOFF.

### 7. Higiene do LESSONS.md (M)
- **Problema:** o arquivo cresce sem limite; lições antigas já absorvidas por protocolos continuam ocupando o orçamento de leitura.
- **Mudança:** a cada N sessões (ou no gatilho de limpeza), mover lições já institucionalizadas para `docs/_arquivo/LESSONS-ARQUIVO.md`, mantendo no vivo só o último mês + lições ainda não viradas de protocolo.
- **Onde:** `LESSONS.md` + nota no protocolo de limpeza.

### 8. Descontinuar formalmente o material de vendas v1 (P)
- **Problema:** `site/` (copy v1) e docs antigos de monetização coexistem com a nova pesquisa (3 versões A/B/C) — risco de um agente implementar a copy superada (mesmo padrão do "mockup superado" que já causou regra anti-histórico).
- **Mudança:** na próxima limpeza, arquivar a copy v1 e marcar `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` como fonte única da página; `site/` novo nasce do zero no plano de execução.
- **Onde:** protocolo de limpeza (aguarda gatilho do Mestre).

### 9. Build em um comando (M — conforto, depois do beta)
- **Problema:** o ciclo porteiro → build → conferir HTML embutido → smoke são 4 passos manuais documentados no protocolo.
- **Mudança:** `tools/build_completo.ps1` que encadeia os 4 e para no primeiro erro, imprimindo o checklist. O protocolo vira "rodar 1 comando + testar no PC limpo".
- **Onde:** `tools/` + simplificação do `PROTOCOLO-DE-BUILD-EXE.md`.

## O que NÃO fazer (anti-escopo)

- Não criar protocolos novos além dos citados — a análise mostra que o sistema já tem protocolo suficiente; o gargalo é adoção, não volume.
- Não automatizar métricas de sessão/dashboards de processo — sem valor direto para o lançamento.
- Não tocar nos canônicos 01–09 fora do item 2 (inventário é doc novo, numerado 10).

## Ordem sugerida de execução (quando o Mestre liberar)

1 → 6 → 4 → 5 (uma sessão curta, só documentos) · depois 2 → 3 (uma sessão, criam os guardas) · 7 → 8 na próxima limpeza · 9 junto do primeiro build beta.
