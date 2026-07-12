# PROTOCOLO — Refino diário do design do sistema (app FlowNC)

**Para:** agente autônomo (Antigravity/Claude Code com acesso ao repo).
**Ideia:** rodar **1× por dia**. Cada rodada encontra **UMA** melhoria de design de alto valor no app,
aplica, verifica, **atualiza os documentos** e registra. Rodando todo dia, o sistema **converge** —
conserta divergências e refina, sem repetir nem regredir.

**Gatilho (o Mestre digita):** *"refino diário do sistema"* → o agente executa este protocolo do início
ao fim. (O "do sistema" é obrigatório para não confundir com o loop do **site** de vendas, doc 19.)

---

## 0. Onde fica a UI real (leia — o alvo não é código Python solto)

- A **UI real do FlowNC é o HTML** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, carregado no
  QWebEngine (`flownc/ui/web_shell.py`; ponte `web_bridge.py`). **Corrigir/refinar a UI = editar esse HTML.**
- Espelho obrigatório: **Design System** `docs/_canonico/03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md`.
  Contrato e DS são **espelhos** — mexeu num, sincroniza o outro.
- **Fidelidade visual é inegociável:** divergência entre app e contrato `01` / DS `03-04` em layout,
  espaço, cor, tipografia, componente, estado ou comportamento **é defeito a corrigir** — não variação.

---

## 1. Fontes de verdade (o alvo — obedecer, não reinterpretar)

| Documento | Papel |
|---|---|
| `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` | contrato visual = a própria UI |
| `docs/_canonico/03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` | tokens/componentes/estados (espelho) |
| `docs/_canonico/09-GUIA-INTERACOES.md` | microinterações, foco, movimento |
| `docs/_canonico/02-CONTEXTO-FLOWNC.md` | fonte de verdade do produto (atualizar ao fim) |
| `docs/operacional/PROTOCOLO-DE-MELHORIAS.md` | ciclo DS → Contrato → Bridge → Core |
| `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` | como homologar app↔contrato |

---

## 2. Os 3 trilhos anti-degradação (iguais aos do loop do site)

1. **Rubrica fixa** (§3) — mede contra o contrato/DS, não contra gosto.
2. **Ledger persistente** — `docs/operacional/MELHORIAS-SISTEMA-LEDGER.md`. Lê antes, escreve depois:
   não repete, não desfaz. (Se ainda não existir, crie com cabeçalho + linha "baseline"; se já
   existir, leia a última linha e continue dela.)
3. **Verificação obrigatória** (§4) — nada fica sem passar no porteiro + testes + revisão visual.

---

## 3. Rubrica de design do app (ordem = prioridade)

Só valem melhorias que ataquem um destes, de cima pra baixo:

1. **Divergência app ↔ contrato `01`** — o defeito nº 1 do projeto (fidelidade inegociável). Alvo:
   fazer o app bater com o contrato.
2. **Divergência contrato `01` ↔ DS `03/04`** — espelhos fora de sincronia.
3. **Componente/estado inconsistente** — mesmo elemento com aparência/comportamento diferente entre telas.
4. **Acessibilidade** — contraste < 4.5:1, foco invisível, navegação por teclado, `aria`.
5. **Interação (guia `09`)** — microinteração faltando, `prefers-reduced-motion`, feedback de estado.
6. **Polimento fino** — espaçamento, hierarquia, alinhamento — só depois de 1–5 limpos.

**Anti-degradação:** melhoria = corrigir um item da rubrica. **Proibido** redesenhar por gosto ou trocar
algo já conforme. Entre duas, escolha **maior impacto e menor risco**.

**Teto de escopo (uma melhoria = pequena):** a rodada aplica UMA mudança atômica que caiba em
**~40 linhas de diff ou 1 componente**. Nada de "reescrever a seção de estados" como se fosse uma só
melhoria — isso vira várias rodadas. Grande demais → quebre e pegue só a primeira fatia hoje.

**Dois modos de melhoria (importante):**
- **(a) Consertar divergência/defeito** — o alvo (contrato/DS) já define o certo. "Direto" = sem
  pedir aprovação ao Mestre (o certo já está definido); **mesmo assim commita na branch, nunca em
  `master`** (Fase 6).
- **(b) Refinar a intenção de design** (mudar o próprio contrato `01`/DS) — isso altera **contrato
  protegido**. NÃO decida sozinho: aplique numa branch de revisão e **descreva no relatório para o
  Mestre aprovar**. Nunca reescreva a intenção de um contrato canônico sem aval.

**Regra "Design System primeiro" (quando for adicionar, mudar ou ajustar algo):**
1. **Use o que já tem.** As cores, tamanhos, letras e peças já estão no Design System (`03/04`). Use
   essas. Não crie uma cor ou um botão novo se já existe um parecido lá.
2. **Comece pelo Design System.** Toda peça nova entra primeiro no `03/04`. Nada aparece na tela do app
   antes de existir lá.
3. **Depois leva pro app**, nesta ordem: Design System → contrato `01` → app. Os dois têm que ficar iguais.
4. **Se precisar de algo que não existe no Design System**, não invente na hora: escreve como sugestão
   numa branch e o Mestre aprova antes de usar.

---

## 4. Pipeline de uma rodada (execute em sequência, sem parar pra perguntar)

**Fase 1 — Auditar.** Leia o ledger (§2) e a rubrica (§3). Rode a **revisão visual** (`PROTOCOLO-DE-
REVISAO-VISUAL.md`) comparando o app com o contrato `01` nas áreas relevantes. Liste candidatos que
ainda **não estão no ledger**. Ranqueie por (impacto ÷ risco).

**Fase 2 — Escolher 1.** Pegue o topo. **Se não houver melhoria de alto valor** (app conforme nas
dimensões 1–5), escreva "convergiu — sem melhoria de alto valor hoje" e encerre. Não invente.

**Fase 3 — Aplicar (atômica).** Siga o ciclo do `PROTOCOLO-DE-MELHORIAS.md`: **DS `03/04` → Contrato
`01` → Bridge (`web_bridge.py`) → Core**, só o necessário pra essa melhoria. Se for modo (b) (§3),
faça numa branch e marque como "proposta" — não em `master`.

> **Design System primeiro:** vai adicionar ou mudar algo? Use as peças que já existem no Design System
> e coloque a mudança lá primeiro. Nada aparece no app antes de existir no Design System. A ordem é
> sempre: Design System → contrato `01` → app. Ver §3.

**Fase 4 — Verificar (obrigatório).**
- Porteiro: `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py` — sem erros.
- Qualidade: `ruff`, `mypy`, `pytest` (venv `flownc/.venv`, PySide6 6.11.1) — **todos verdes**.
- Visual: confira **app ↔ contrato** na área tocada + **sem regressão** de nenhum item do ledger.
  - **A rubrica nº1 é "app↔contrato" — então a verificação tem que olhar o APP de verdade.** Abra o
    app e tire **screenshot antes/depois** (artefato obrigatório da rodada; anexe/aponte o caminho no
    relatório). "Renderizar o contrato `01`" só prova o contrato consigo mesmo, não que o app bate.
  - **Rodada headless** (agente de madrugada, sem tela pra abrir o app): NÃO ataque a rubrica nº1
    (app↔contrato) — sem screenshot não há como confirmar. Restrinja-se às dimensões auditáveis por
    leitura de arquivo: **nº2 (contrato↔DS)** e trechos de nº3–5 verificáveis no HTML/CSS. Deixe a
    nº1 marcada como "pendente de verificação visual" no relatório.
- Se algo falhar: **reverta** e registre a tentativa como "revertida". Não deixe defeito no repo.

**Fase 5 — Atualizar os documentos (o passo que o Mestre exige).**
- `HANDOFF.md` — o que foi feito nesta rodada + onde parou + próximo (≤20 linhas).
- `docs/_canonico/02-CONTEXTO-FLOWNC.md` — consolidar o duradouro (enxuto, sem duplicar).
- Se mexeu na UI: confirmar que **contrato `01` e DS `03/04` ficaram espelhados** (senão é dívida de sincronia — corrija ou registre).
- `LESSONS.md` — se aprendeu algo que não pode repetir.
- `PLAN.md` — se a melhoria afeta/conclui um item do plano (riscar concluído, nunca remover).
- `MEMORY.md` — só se mudou o estado macro do projeto.
- `MELHORIAS-SISTEMA-LEDGER.md` — a linha da rodada (o quê, por quê, arquivos, resultado).

**Fase 6 — Registrar.** Commit atômico na branch `refino-sistema` (uma branch acumulando as rodadas):
```
git rev-parse --verify refino-sistema >/dev/null 2>&1 && git checkout refino-sistema || git checkout -b refino-sistema
git add -A && git commit -m "refino: <resumo>"
```
Use `-b` só quando a branch **ainda não existe**; nas rodadas seguintes é `checkout` normal, senão
`-B` recria a branch do zero e **descarta as rodadas anteriores ainda não promovidas**. **Sem push**
(regra do projeto). Não commite em `master`.

> **Atenção — docs vivos ficam presos na branch.** HANDOFF/CONTEXTO/LEDGER/MEMORY atualizados na Fase 5
> vão junto para `refino-sistema`, **não** para `master`. Enquanto você não promover a branch, o `master`
> segue com docs velhos e a próxima sessão "continuar" parte de informação desatualizada — o oposto do
> §9. Duas saídas, escolha a sua: **(A)** promover a branch todo dia (rápido, mantém `master` verdadeiro);
> **(B)** deixar acumular e, ao promover, revisar o encadeamento dos docs. O relatório (§5) sempre lembra
> qual está pendente de promoção.

---

## 5. Relatório final da rodada (entrega ao Mestre)

**Formato obrigatório: lista numerada clara, em linguagem simples (o Mestre não é técnico).**
Cada item = uma alteração feita, dizendo em qual arquivo, o que mudou e o efeito prático
(inclusive "nada muda na tela", quando for o caso). Sem jargão — usar analogia curta quando ajudar.
O Mestre precisa ter certeza do que foi alterado só lendo a lista.

Curto:
- **Melhoria aplicada:** o quê e qual item da rubrica atacou (e se foi modo (a) direto ou (b) proposta).
- **Antes → depois:** 1 frase cada + **screenshot do app** (obrigatório se atacou a rubrica nº1;
  aponte o caminho). Se foi rodada headless, diga "sem screenshot — nº1 não atacada".
- **Verificação:** porteiro + ruff/mypy/pytest + revisão visual — tudo verde? (ou "nº1 pendente de
  verificação visual", se headless).
- **Docs atualizados:** liste quais (HANDOFF, CONTEXTO, LEDGER, etc.).
- **Estado da branch:** commitado em `refino-sistema`; **pendente de promoção pra `master`** (para o
  Mestre lembrar que `master` ainda tem docs velhos).
- **Próximo candidato:** o 2º do ranking (visibilidade do que vem amanhã).
- Encerrar: *"Rode 'refino diário' de novo amanhã para a próxima melhoria."*

---

## 6. Comandos curtos para o Mestre

> Sempre com **"do sistema"** — é o que distingue do loop do **site** de vendas (doc 19). Alvo aqui = o
> app FlowNC (contrato `01` + DS). Branch = `refino-sistema`.

### Rodada normal (aplica + commita na branch refino-sistema, sem push)
```
refino diário do sistema
```

### Teste (aplica + verifica + mostra antes/depois, SEM commitar)
```
refino diário do sistema, modo teste
```

### Promover pra produção (merge refino-sistema → master; depois você builda o EXE se quiser)
```
promova o refino do sistema
```

**Como funciona:** o agente lê este arquivo e executa as Fases 1–6 sozinho (audita app↔contrato,
escolhe 1 melhoria, aplica pelo ciclo DS→Contrato→Bridge→Core, verifica, atualiza os documentos,
registra no ledger). Na **rodada normal** commita na branch `refino-sistema` sem push. No **modo teste**
não commita — deixa a mudança na área de trabalho pra você inspecionar. Em nenhum caso toca `master` —
promoção é manual (`promova o refino`). Se refinar a intenção de um contrato canônico, vira **proposta**
pra você aprovar. Se o app já estiver conforme, declara "convergiu" e para.

## 7. Modelo recomendado
**Gemini 3 Pro** ou **Claude Opus/Sonnet (Thinking)** — auditar fidelidade visual e detectar regressão
exige raciocínio. Flash tende a não perceber divergência fina.

## 8. Rodar todo dia sem esquecer (opcional)
Se quiser, dá pra agendar o gatilho "refino diário" (tarefa agendada do Antigravity / Scheduled Tasks)
num horário fixo. Mas mantenha o modo **preview/branch + sua aprovação** — a tarefa agendada só prepara
a melhoria na branch `refino-sistema`; quem promove pra `master`/EXE é você.

---

## 9. Por que converge (não vira retrabalho)
- **Ledger** impede repetir/desfazer → cada dia parte de um estado melhor.
- **Rubrica ordenada** ataca primeiro o que importa; limpou 1–5, **declara convergência** em vez de forçar.
- **Docs atualizados a cada rodada** mantêm HANDOFF/CONTEXTO sempre verdadeiros — o próximo agente nunca
  parte de informação velha.
