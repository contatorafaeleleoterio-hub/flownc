# PLAN — FlowNC (plano vivo)

Status: **ativo** · última revisão: 2026-07-14 (refino de plano concluído: disambiguate → atomize → resilience → validate)
status: pronto

> **★ PLANO ATUAL = Correções da auditoria do painel.**
> Fonte única: **`docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`**
> (18 itens no índice de acompanhamento, nunca renumerar — riscar ao concluir: tarefas 1–11 e 14 ATIVAS; tarefas 12–13 🗄️ ARQUIVADAS em 14/07 [guia de primeiros passos adiado, decisão do Mestre]; tarefas 15–18 ✅ já concluídas em 06/07).
> Relatório dos achados: `00-RELATORIO-AUDITORIA.md` na mesma pasta.

## Onde estamos
- **REDESIGN GERAL (P1 Manual da Marca, P2 Site v2, P3 Imagens, P4 Painel): CONCLUÍDO** ✅ — site v2 publicado, build gerado.
- **Auditoria de Copy:** Análise e refinamento da [AUDITORIA-360.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md) concluídos. Propostas salvas no projeto em [REFINAMENTO-AUDITORIA-COPY.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/REFINAMENTO-AUDITORIA-COPY.md) com 2 versões de copy refinada por bloco.
- **Próximo passo:** **Perguntar** ao Mestre qual versão de copy (das 2 em `REFINAMENTO-AUDITORIA-COPY.md`) usar por bloco. Critério de conclusão: escolha registrada bloco a bloco → depois **aplicar** a escolha em `site/index.html`, `site/mobile.html` e nos arquivos de `site/v3/` que já estão em produção/uso ativo — **isto NÃO inclui `site/v3/d.html`**, que tem copy própria e já congelada (Cenário 1 D1–D7), com decisão de publicação separada no item 1 da "Fila de frentes" abaixo. Critério: os arquivos tocados têm o texto escolhido, sem divergência entre eles, e `d.html` continua intocado. **[CRÍTICO — publica no site em produção]** Se falhar (Mestre não decide, ou aplicação gerar divergência entre os arquivos): não publicar/fazer deploy com divergência; manter `site/index.html` e `site/mobile.html` como estão publicados agora até a aplicação ficar consistente (esses dois caminhos são a página de vendas em produção — o nome do arquivo não muda mesmo quando o conteúdo/copy dentro dele é atualizado; não se referir ao conteúdo por rótulo de versão como "copy v2", porque esse rótulo fica desatualizado assim que o conteúdo mudar — usar sempre o caminho do arquivo como referência do que está no ar). Verificar sucesso antes de considerar concluído: abrir os arquivos tocados e comparar o texto de cada bloco lado a lado.
  - **Nota de dependência:** esta decisão de copy (qual versão da REFINAMENTO-AUDITORIA-COPY.md usar) e a decisão do item 1 da Fila de frentes (destino de `d.html`) são **duas frentes de copy separadas e independentes entre si** — nenhuma depende do resultado da outra. Mas **ambas** juntas são "a copy" que bloqueia o início do item 2 da Fila de frentes (correções do painel): ver nota no item 2.

## Fila de frentes (ordem de prioridade)

> **➡️ A fila detalhada de planos agora vive em `docs/planos/FILA.md`** (organizador único, ordem confirmada pelo Mestre). Esta seção abaixo é histórico e será consolidada lá.

### Histórico (revisto 14/07/2026)
1. **[CRÍTICO — decide o que vai ao ar no site]** Decidir o destino de `site/v3/d.html` (página storytelling, copy Cenário 1 D1–D7 aprovada/congelada, pronta mas fora do ar). Passo atômico: **perguntar** ao Mestre uma de três opções — publicar no lugar de `index.html` / rodar A/B / manter parado. Critério de conclusão: uma das três opções escolhida e registrada aqui. Se falhar (Mestre não decide nesta sessão): não publicar nada por conta própria; `site/index.html` e `site/mobile.html` continuam exatamente como estão publicados agora, sem alteração — essa é a parada segura (referência sempre pelo caminho do arquivo em produção, não por rótulo de versão de copy, que muda de nome com o tempo). Verificar sucesso antes de avançar para a frente 2: decisão anotada nesta linha do `PLAN.md`.
2. Executar as correções da auditoria do painel — fonte única: `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` (tarefas 1–11 e 14, cada uma já quebrada em passos atômicos, com resiliência e `[CRÍTICO]` marcados dentro do próprio backlog). **Retomar só depois das DUAS frentes de copy estarem fechadas:** (a) a decisão de qual versão de `REFINAMENTO-AUDITORIA-COPY.md` aplicar (linha "Próximo passo" em "Onde estamos" acima) E (b) o item 1 desta mesma lista (destino de `d.html`) — as duas são independentes entre si, mas ambas precisam estar concluídas antes de começar esta tarefa 2. Tarefas 12–13 (guia de primeiros passos) foram **arquivadas em 14/07** — o Mestre decidiu não adicionar essa feature agora; fora do plano ativo. Se qualquer tarefa do backlog quebrar pytest/ruff/mypy ou o contrato, seguir a regra de parada segura descrita no topo da seção "Tarefas" do backlog (reverter via git, não commitar quebrado). Verificar sucesso antes de avançar para a frente 3: todas as tarefas 1–11 e 14 do backlog marcadas concluídas.
3. Retomar a Refatoração da Página de Vendas — etapas restantes (itens 1–2 e 7–14 do índice de `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/00-PLANO-EXECUCAO.md`) — só depois das frentes 1 e 2 desta lista estarem fechadas (frente 1 = destino de `d.html`; frente 2 = correções do painel).

## Pendências fora do backlog (decisão do Mestre)
- `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` — PENDENTE DE EXECUÇÃO desde 02/07; decidir se ainda será rodado ou arquivado.
- `docs/PLANEJAMENTO/PLANO-CAPTURA-EMAIL.md` — pendências do Mestre (Resend/teste celular); prazo próprio "Remover até 18/07".

## Regras de processo (não rediscutir)
- **MOCKUP/CONTRATO PRIMEIRO:** toda mudança visual nasce no DS (`03`/`04`) → contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` → app (`flownc/`). Sem "port aproximado"; conferir fidelidade item a item.
- **UI real = HTML no QWebEngine** (`flownc/ui/web_shell.py`); lógica em `flownc/ui/web_bridge.py`.
- **Pausar a cada etapa** e esperar "pode seguir" do Mestre.
- **Verificar sem regressão:** testes pelo venv `flownc/.venv` (PySide6 6.11.1).
- **Acompanhamento de plano:** regra global do `~/.claude/CLAUDE.md` — índice numerado, riscar concluídas, resumo no início/fim de sessão.

---

### Arquivado
- Redesign Geral (P1–P4) concluído 06/07/2026; planos arquivados em `docs/_arquivo/2026-08-04-sem-previsao/PLANEJAMENTO/REDESIGN-GERAL/` (só consulta histórica — não abrir em sessão normal).
- Refatoração do Painel (9 itens) concluída 02/07/2026.
- Plano UX Explorer (28 etapas) executado até 06/07 e **revisado pela auditoria** — divergências viraram o backlog atual; docs marcados como revisados/superados.
