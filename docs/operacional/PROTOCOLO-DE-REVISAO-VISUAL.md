# PROTOCOLO DE REVISÃO VISUAL — FlowNC (pós-implementação)

> **Gatilho:** "rodar a revisão visual" · "revisar a fidelidade visual" · **ao fim de qualquer implementação que toque a interface**.
> **Regra de sugestão (obrigatória para o agente):** ao concluir uma implementação com componente visual, o Claude **deve sugerir ao Mestre a execução deste protocolo** antes de dar a tarefa por encerrada. A implementação visual não está "pronta" sem esta revisão.
> **Papel:** auditar a fidelidade estética e interativa do app contra o contrato visual (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) e o Design System (`03`/`04`). "Port aproximado" = defeito, não variação aceitável.

---

## 1. Escopo e economia
- Revisar **apenas as telas/áreas tocadas** pela implementação recém-concluída (não auditar o app inteiro a cada rodada; auditoria completa só quando o Mestre pedir).
- Como a UI real é o próprio HTML do contrato no QWebEngine, a revisão foca em: (a) o **contrato** ficou fiel ao DS? (b) o **app** renderiza/comporta-se igual ao contrato aberto no navegador? (c) a **ponte** (`web_bridge.py`) entrega os dados que a tela espera?

## 2. Setup da inspeção lado a lado
- Mockup no navegador: `Start-Process "docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html"`
- App em desenvolvimento: `flownc/.venv/Scripts/python.exe -m flownc`
- Alternativa automatizada: QA real `flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py` (gera screenshots + `_qa_findings.json`).
- **Regra de ouro (mockup primeiro):** qualquer correção encontrada nasce no contrato `01` (após DS, se for componente) — nunca direto no app.

## 3. Checklist — estrutura e zonas de layout
- **Top bar:** título da tela correto e à esquerda; breadcrumbs e chip de pasta-fonte; sem seletores redundantes.
- **Gaveta de navegação (`.sbnav`):** colapso (Ctrl+B) suave em 160ms; item ativo laranja com texto escuro; itens futuros opacos com aviso "em breve"; logotipo oficial `logo_flownc.png` no topo.
- **Compositor de lote:** 4 abas segmentadas (Substituir, Inserir, Renomear, Remover); campos de âncora aparecem conforme a aba; dica da aba Remover idêntica ao contrato.

## 4. Checklist — tokens do Design System
- **Cores:** ação/seleção = laranja `#E85D04` com texto escuro `#21130A` (**proibido branco sobre laranja**); anel de foco azul (`--ring`) 3px em `:focus-visible`; chips por tipo: Substituir laranja · Inserir verde · Renomear azul · Remover vermelho · Alerta âmbar.
- **Tipografia:** geral IBM Plex Sans; números/códigos/G-code IBM Plex Mono.
- **Alturas:** CTA 56px · botão padrão 44px · campo 40px · fantasma 34px.
- **Espaçamento/raios:** escala `4·8·12·16·24·32·40·48·64` px; raios XS 2 / SM 4 / MD 8 / LG 14.

## 5. Checklist — fluxo e interatividade
- Clique em chip expande a gaveta `.exprow-expand` sob a linha, fluida.
- Gaveta expansível mostra "Editar"/"Excluir" e avisos de conflito estilizados por tipo.
- Sem elementos legados (ex.: lista de cartões antiga na base da tela Lote).
- Sem modais/popups nativos do Chromium — só componentes do DS.

## 6. Homologação (quando a alteração visual está pronta)
1. `ruff check .` e `mypy` limpos.
2. `pytest` inteiro com código 0 (venv `flownc/.venv`).
3. Comparação lado a lado app↔contrato validada nas áreas tocadas (seções 3–5).
4. Se a mudança for candidata a release: gerar o .exe pelo `PROTOCOLO-DE-BUILD-EXE.md` e repetir a olhada rápida no executável.

## 7. Saída
Reportar ao Mestre em **lista simples, sem jargão**: o que foi conferido, o que está fiel e o que divergiu (cada divergência com `arquivo:linha` ou screenshot). **Só corrigir divergência após aprovação do Mestre.**
