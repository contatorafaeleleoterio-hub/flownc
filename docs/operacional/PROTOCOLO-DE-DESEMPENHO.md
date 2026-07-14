# PROTOCOLO DE DIAGNÓSTICO E OTIMIZAÇÃO DE DESEMPENHO

> **Gatilho:** "está travando" · "está lento" · "melhorar o desempenho" · "otimizar" · "reduzir uso de processo/CPU".
> **Entrada:** um sintoma de lentidão, de preferência com o cenário que o dispara (ex.: "trava com muitos programas").
> **Saída:** lista de críticas (causas confirmadas), lista de ações de correção, execução em loops até a meta de ganho, com medição antes/depois.
>
> Baseado na sessão de 2026-07-13, que reduziu o travamento com muitos programas em ≥50% (medido: selecionar todos 248 ms → 0,9 ms; criar edição 217 ms → 75 ms com 300 programas).

---

## 0. Princípios

1. **Medir, não achar.** Toda causa é **CONFIRMADA** (com evidência em `arquivo:linha` e/ou número medido) ou **HIPÓTESE**. Nunca otimizar por palpite.
2. **Fluxo do FlowNC = JS (painel) → ponte Python (`web_bridge.py`) → core.** O gargalo quase sempre está na **fronteira**: número de idas ao Python, tamanho do estado que trafega, e leitura de disco na thread da interface.
3. **Regressão zero.** `ruff` + `mypy` + `pytest` verdes antes e depois de cada loop. A fidelidade visual do contrato `01` é inegociável — otimizar o "como", nunca o "o quê".
4. **Loops curtos com gate.** Um alvo por loop; verificar; reportar; só seguir com "pode seguir". A meta de ganho é definida com o Mestre no início (padrão: ≥50%).
5. **Economia de contexto.** Ler só os arquivos do caminho quente. Sem fan-out de subagentes (máx. 2, e só se necessário).

---

## 1. Fase 1 — Diagnóstico (somente leitura)

### A. O que LER (o caminho quente, nesta ordem)
- `flownc/ui/web_bridge.py` — a ponte: onde cada clique vira trabalho em Python.
- `flownc/ui/lote_scan.py` e `flownc/core/matcher.py` — o motor de varredura/substituição.
- `flownc/core/folder_monitor.py` — vigilância de pasta (polling + watcher).
- O bloco `<script>` do contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — em especial `render`, `renderFiles`, `ajustaOverflow` e os `_bridge()` de cada ação.
- **Proibido:** varredura global, `_descarte/`, arquivos fora do caminho do sintoma.

### B. Os 8 gargalos-padrão do FlowNC (checklist de onde olhar primeiro)
Esta lista saiu da auditoria de 2026-07-13; use como roteiro de suspeitos:

1. **Chamada por item em vez de em lote.** Ação que percorre N programas fazendo 1 ida ao Python por programa, cada uma devolvendo o estado inteiro e redesenhando a tela → custo **quadrático** (N×N). *Era o pior vilão.* Suspeitos: "selecionar todos", shift-select, aplicar a vários.
2. **Redesenho total da tela a cada interação.** `renderFiles()` apaga e reconstrói **todas** as linhas do DOM mesmo para marcar 1 caixinha.
3. **Leitura de disco na thread da interface.** `_rebuild_derived` → `_scan_lote` relê **todos** os arquivos do escopo a cada criação/remoção de edição → a janela congela ("não respondendo").
4. **Render duplo.** Um `@Slot` que emite `stateChanged` **e** devolve o estado no callback → o painel renderiza 2×.
5. **Estado inteiro trafegando sempre.** Cada resposta carrega todos os programas + chips + biblioteca + modelos em JSON, mesmo quando só 1 campo mudou.
6. **Monitor caro.** Um `QFileSystemWatcher` por arquivo (1 handle do Windows por programa) somado ao polling.
7. **Operações pesadas 100% síncronas.** Publicar/Conferir/Verificar lendo e gravando N arquivos com a janela travada.
8. **Micro-ineficiências no motor.** Reconstruir um `set` de nomes a cada chamada (`no_escopo`), recriar a string inteira a cada ocorrência, medir largura de cada chip forçando reflow por elemento (`ajustaOverflow`).

### C. Saída da Fase 1 (o que entregar ao Mestre)
- **Lista de críticas** — cada causa com `arquivo:linha`, marcada CONFIRMADA/HIPÓTESE e por que trava.
- **Lista de ações** — numerada, ordenada por impacto × custo, cada uma com o modelo mínimo capaz (pequeno/intermediário/avançado).
- **Gate:** esperar "pode seguir" antes de tocar em código.

---

## 2. Fase 2 — Execução em loops (escrita)

Um loop = uma causa. Padrão de cada loop:
1. Aplicar a correção mínima que ataca a causa raiz (não reescrever o que já funciona).
2. `ruff check` + `pytest` (e `mypy` nos arquivos tocados) verdes.
3. Reportar o que mudou em 2–3 linhas; seguir para o próximo.

**Ordem recomendada** (maior impacto e menor risco primeiro): lote > cache de leitura > render incremental > operações em background > monitor > micro-ineficiências.

### Correções que funcionaram (referência da sessão 2026-07-13)
- **Selecionar em lote:** o painel chama `selectPrograms(idsJSON, sel)` (que já existia na ponte) em vez de `selectProgram` num laço. Uma ida, um render.
- **Cache de texto por `mtime_ns`:** `web_bridge` guarda `{id: (mtime_ns, texto)}` e só relê do disco o arquivo que mudou. `_scan_lote`, publish e o verificador usam o mesmo cache. Invalidar o cache ao apagar/renomear/remover programa.
- **Escopos pré-computados:** calcular o `set` de nomes de cada edição **uma vez** por rebuild, não a cada programa × edição.
- **Publish/verificador só no escopo:** pular programas que nenhuma edição toca — não ler nem gravar.
- **Render duplo:** slots cujo callback JS já renderiza **não** emitem `stateChanged`.
- **Caminho rápido de seleção no painel:** se a lista de programas/chips não mudou (só a seleção), atualizar apenas as caixinhas via `data-fi`, sem reconstruir o DOM. Comparar por um hash barato do `state.programs`.
- **`ajustaOverflow` em 3 fases:** primeiro todos os *resets* (escritas), depois todas as *medições* (leituras), depois os ocultamentos — evita reflow por célula.
- **Monitor enxuto:** vigiar só a pasta (1 watcher), deixar o polling cobrir mudança de conteúdo dos arquivos.

### Cuidado (o que NÃO forçar)
- Tornar `publish` assíncrono quebra a suíte de testes que o chama de forma síncrona por um ganho pequeno — **não vale** salvo pedido explícito, e aí com adaptação dos testes.
- A **primeira leitura** de uma pasta grande (~1 s por centena de arquivos) é custo de disco inevitável; ela já roda em thread separada com overlay — não confundir com travamento.

---

## 3. Fase 3 — Medição e fechamento

1. **Benchmark antes/depois** com um cenário realista (ex.: 300 programas gerados num tmp). Cronometrar as ações que travavam: selecionar todos, criar/remover edição, publicar. Guardar os números.
2. **Meta atingida?** Comparar com o alvo combinado (padrão ≥50%). Se não bateu, novo loop no próximo maior gargalo; se bateu, **pausar e reportar**.
3. **Verdes finais:** `ruff` + `pytest` + `mypy` (arquivos tocados).
4. **Build só se o Mestre pedir** (ver `PROTOCOLO-DE-BUILD-EXE.md`): commit → `verificar_projeto.py` → build → conferir HTML embutido = contrato. Gerar o `.exe` **não** publica no site (passo separado de Releases).
5. **Registrar** o ganho medido e as causas no `HANDOFF.md`/`02-CONTEXTO-FLOWNC.md` se for duradouro.

---

## 4. Resumo de uma linha
Medir o caminho quente (painel → ponte → core) → críticas com evidência → corrigir por loops (lote > cache > render incremental > background) → benchmark antes/depois até bater a meta → verdes → pausar.
