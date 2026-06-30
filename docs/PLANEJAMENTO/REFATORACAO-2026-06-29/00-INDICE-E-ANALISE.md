# Refatoração do Painel — Índice e Análise (2026-06-29)

> **Status desta sessão:** apenas **mapeamento e clareza**. Nada foi alterado no código.
> Cada item abaixo tem um **plano isolado** próprio (arquivos `ITEM-0X-*.md` nesta pasta),
> a ser detalhado e executado **um por vez**, com aprovação do Mestre a cada etapa.

## Como este conjunto está organizado (decisão de processo)
Modelo **híbrido** (boa prática p/ este projeto, que usa OpenSpec uma-mudança-por-vez):
- **Este índice** = mapa geral, análise, ordem/prioridade, dependências e status.
- **Um arquivo por item** = plano isolado; o agente abre só o do item que vai atacar.
- Processo de cada item visual: **DS (`03`/`04`) → contrato (`01-PAINEL-CONTRATO-VISUAL.html`) → app (`flownc/`)**, conferindo fidelidade item a item, com pausa para aprovação.

---

## A. Análise de performance (a "lentidão geral")

Sintomas relatados pelo Mestre: editor demora a abrir; às vezes **trava numa tela** sem responder; abrir pasta com **muitos programas** demora a listar. O Mestre pediu diagnóstico e, se fosse limitação de tecnologia, decidir a troca.

**Causa raiz (não é a tecnologia — é o código):**

1. **Editor desenha o arquivo inteiro de uma vez, sem virtualização.** `renderEditor2D` (contrato `01`, ~linha 2489) cria uma caixinha HTML **por linha**, pinta **cada código** com regex, e depois **prega um ouvinte de clique em cada `.tok` e cada `.eline`** (linhas ~2505–2515). Programa de 2.000 linhas ⇒ dezenas de milhares de nós + ouvintes criados de uma vez, **síncrono** → editor lento e travamento.
2. **Cada clique relê TODOS os arquivos do disco.** No Python, `_rebuild_derived` → `_scan_lote` (`flownc/ui/web_bridge.py`) abre e lê todos os programas a cada marcação/edição e devolve o estado inteiro. Sem cache. Custo O(N) por clique.
3. **Lista de programas redesenhada inteira** (`renderFiles`/`renderImporter`) — mesmo problema, em menor grau.

**Veredito:** **NÃO trocar a tecnologia (QWebEngine).** O motor é pesado só pra iniciar/empacotar (~559 MB), mas a lentidão **durante o uso** vem dos 3 pontos acima, todos corrigíveis.

**Solução recomendada (boas práticas):**
- **Editor:** adotar **CodeMirror 6** (gratuito, licença **MIT**, comercial liberado, **offline**, embarcado) no lugar do editor montado à mão. Virtualização e realce de sintaxe nativos; mantém coloração por famílias de código. Mata abertura lenta e travamento. (Monaco/VS Code é parente mais pesado; CodeMirror é o ponto certo p/ "bloco de notas de G-code".)
- **Python:** **cache de leitura** — ler cada arquivo uma vez, guardar em memória, reprocessar só o que muda; evitar devolver o estado inteiro a cada clique.
- **Lista de programas:** virtualizar/renderizar em pedaços.
- **Medir antes e depois** (tempo de abrir editor; tempo de carregar ~500 arquivos) p/ provar o ganho.

---

## B. Mapa dos itens (ordem sugerida + dependências)

| # | Item | Tipo | Plano | Status |
|---|------|------|-------|--------|
| 1 | **Performance** (CodeMirror 6 + cache Python + lista virtualizada + medição) | Técnico/UI | `ITEM-01-performance.md` | pendente |
| 2 | **Bug de seleção** (desmarcar continua "editando") + auditoria de estado | Bugfix | `ITEM-02-bug-selecao.md` | pendente |
| 3 | **Reset automático após executar** (zera edições + indicadores) | Comportamento | `ITEM-03-reset-pos-execucao.md` | pendente |
| 4 | **Botão "Limpar edições"** (reset manual completo) | UI+Comportamento | `ITEM-04-limpar-edicoes.md` | pendente |
| 5 | **Coluna "Editado"** (indicador ✓ discreto por programa) | UI | `ITEM-05-coluna-editado.md` | pendente |
| 6 | **Acesso rápido a modelos salvos** (popover) + botão salvar acende | UI/UX | `ITEM-06-modelos-salvos.md` | pendente |
| 7 | **Config inicial** — 5 máquinas MAQ-01..05 + semear biblioteca de snippets | Dados/Backend | `ITEM-07-config-inicial.md` | pendente |
| 8 | **Seletor de comando** (Fanuc/Siemens/...) real, ligado à biblioteca/regras por máquina | Backend+UI | `ITEM-08-seletor-comando.md` | pendente |
| 9 | **Menu do usuário** — remover "Rafael", estado neutro (pré-login) | UI | `ITEM-09-menu-usuario.md` | pendente |

**Ordem recomendada:** começar pelo **1 (performance)** e **2 (bug de seleção)** — são a base e o conserto que melhora todo o resto. Depois 3→4→5 (estado/indicadores andam juntos), 6 (UX modelos), 7→8 (dados e comando, 8 depende de 7), 9 (rápido, independente).

**Dependências:** 4 reaproveita o reset do 3. 8 depende de 7 (biblioteca por máquina semeada). 5 e 3/4 compartilham a noção de "programa editado".

---

## C. Decisões já fechadas (não rediscutir)
- **Item 6 (UX):** ícone de **salvar** = salvar (acende em laranja quando há texto digitado); **abrir modelos salvos** = botão separado com ícone de **marcador/estrela** → popover. Botões de salvar atuais permanecem.
- **Item 8 (comando):** "comando" = controle/linguagem da máquina (Fanuc, Siemens, Haas, Mazak). Define quais códigos existem, regras de inserção e o **significado** de cada código (mesmo código pode mudar de função entre comandos). Amarrar ao **perfil de máquina** já existente (cada máquina guarda seu comando + sua biblioteca). Hoje existe só um menu visual ("Fanuc" ativo, demais "Em breve", contrato ~linha 2994) — tornar real.
- **Performance:** manter QWebEngine; adotar CodeMirror 6.

---

## D. Orientações para o próximo agente
1. **Leia primeiro:** `CLAUDE.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md` + **este índice**.
2. **Trabalhe um item por vez.** Abra só o `ITEM-0X-*.md` do item escolhido; detalhe o plano dele (se ainda for stub) antes de codar.
3. **Regra de ouro visual:** toda mudança de UI nasce no **DS** → depois **contrato `01`** → depois **app**. Nada de "port aproximado". Conferir fidelidade item a item.
4. **Pausar a cada etapa** e esperar "pode seguir" do Mestre (override do Mestre).
5. **UI real = HTML no QWebEngine.** Corrigir UI = editar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`; lógica de backend em `flownc/ui/web_bridge.py`.
6. **Verificar sem regressão:** rodar os testes pelo venv `flownc/.venv` (PySide6 6.11.1); QA real via `flownc/tests/qa_agent_test.py`.
7. **Atualize o status** na tabela B e o `HANDOFF.md` ao fim de cada item.

## E. Arquivos-chave (referência rápida)
- UI/contrato: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- Ponte Python: `flownc/ui/web_bridge.py` · shell: `flownc/ui/web_shell.py`
- Núcleo: `flownc/core/` (`inplace_save.py`, `matcher.py`, `library_store.py`, `machine_store.py`)
- DS: `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04-DESIGN-SYSTEM.md`, `05-MAPA-ELEMENTOS.md`)
- Caminhos/perfil de máquina: `flownc/app_paths.py`, `flownc/core/machine_store.py`
