# PROTOCOLO-AUDITORIA-CLAUDE-MD-v1.1

**Objetivo:** Auditar, limpar, reestruturar e instalar o aparato completo de contexto do Claude Code (`CLAUDE.md`, `CLAUDE.local.md`, `.claude/rules/`, `.claude/skills/`, hooks em `settings.json`) em qualquer projeto, maximizando adesão às regras sem inflar o consumo de tokens.

**Escopo:** CLAUDE.md + todo o aparato ao redor (hooks, `.claude/rules/`, skills, `CLAUDE.local.md`).

**Como invocar:** No início de uma sessão nova, dentro do projeto-alvo:
```
Execute o PROTOCOLO-AUDITORIA-CLAUDE-MD neste projeto.
```

**Regra de execução:** Cada fase termina em um **GATE** binário (PASS/FAIL). Só avança com PASS. Se FAIL, para e reporta o bloqueio — não segue especulando.

**Sem relatório separado:** As mudanças são aplicadas direto nos arquivos. Um resumo curto vai no chat, na conclusão do GATE 6.

**Modelo por fase (menor modelo capaz):** Fases 0, 4, 5 = **pequeno** (mecânico). Fases 1 e 3 = **avançado** (exigem julgamento). Fases 2 e 6 = **intermediário**.

---

## MODELO MENTAL (ler antes de executar)

Quatro baldes. Toda regra encontrada ou proposta deve cair em um deles:

| Mecanismo | Quando usar | Característica |
|---|---|---|
| **CLAUDE.md / .claude/rules/** | Preferência de estilo, convenção, contexto que o Claude avalia contra a situação | Consultivo — o modelo julga relevância |
| **Hook (settings.json)** | Regra que precisa disparar SEMPRE, sem exceção (rodar linter após editar, bloquear `rm -rf`) | Determinístico — executa mecanicamente |
| **Skill (.claude/skills/)** | Conhecimento/workflow relevante só às vezes, com assets (templates, scripts) | Sob demanda — só carrega quando invocado |
| **CLAUDE.local.md** | Preferência pessoal do dono, que não vai pro git nem pro time | Privado — auto-gitignored |

Teste rápido: "precisa acontecer 100% das vezes?" → SIM = hook. "Só vale em tarefas específicas?" → SIM = skill. "É só meu?" → SIM = local.

---

## FASE 0 — DESCOBERTA (modelo pequeno)

Mapear o estado atual antes de tocar em nada.

**Ações:**
1. Verificar existência e tamanho (linhas + tokens estimados) de: `~/.claude/CLAUDE.md` (global — reportar, **não modificar** sem autorização), `./CLAUDE.md`, `./CLAUDE.local.md` (checar se está no `.gitignore`), `.claude/rules/*.md`, `.claude/skills/*/SKILL.md`, `.claude/settings.json` e `settings.local.json` (existência + bloco `hooks`).
2. Monorepo: mapear também `CLAUDE.md` de subpastas (carregam sob demanda — mapear, mas fora do orçamento de linhas do raiz).
3. `git log --oneline -- CLAUDE.md` — ver se é versionado/mantido ou estático/esquecido.
4. Contar `@path/to/file` dentro do CLAUDE.md raiz. **Imports carregam por inteiro no boot** — o custo real do raiz é (suas linhas + tudo que os `@imports` puxam), não só o número de linhas do arquivo.

**Saída:** inventário simples (só no chat) — o que existe, tamanho de cada peça, se está no padrão ou é ad-hoc/gerado por `/init` sem curadoria.

### GATE 0
- PASS: inventário completo, nada ilegível/corrompido.
- FAIL: `settings.json` com JSON inválido → corrigir antes de prosseguir (hooks quebrados falham em silêncio).

---

## FASE 1 — AUDITORIA E CLASSIFICAÇÃO (modelo avançado)

Passar regra por regra de cada arquivo da Fase 0 e classificar em um dos baldes.

**Critério (por linha/regra existente):**

| Situação | Destino |
|---|---|
| Remover faria o Claude errar algo que hoje acerta? | MANTÉM |
| Já é inferível do código (ex: "usamos TypeScript")? | CORTA |
| Aspiracional/vaga ("código limpo", "seja consistente")? | Reescrever como regra testável, ou CORTAR |
| Precisa disparar 100% das vezes, sem julgamento? | HOOK |
| Relevante só em tarefas específicas? | SKILL |
| Preferência pessoal do dono? | CLAUDE.local.md |
| Tópico extenso, só parte do projeto (ex: G-code/Fanuc)? | `.claude/rules/<topico>.md` |
| Regra válida, mas ambígua no texto? | REESCREVER (não cortar) |

**Ações:**
1. Classificar cada regra.
2. Para regras **genuinamente ambíguas** (não dá pra decidir só lendo — "não sei se ainda vale ou é resquício antigo"), acionar a fase interativa (Anexo A) via **AskUserQuestion, em lote**.
3. Não perguntar sobre cortes óbvios (aspiracional, inferível do código). Só perguntar quando depende de contexto que só o Mestre tem.

### GATE 1
- PASS: toda regra tem classificação definida.
- FAIL: existem itens "incertos" sem resposta → disparar a fase interativa antes de prosseguir.

---

## FASE 2 — REESTRUTURAÇÃO (modelo intermediário)

Definir o layout final com base na Fase 1.

**Estrutura-alvo:**
```
~/.claude/CLAUDE.md          → só o verdadeiramente global (todos os projetos)
./CLAUDE.md                  → raiz do projeto, enxuto, vai pro git
./CLAUDE.local.md            → pessoal, auto-gitignored
.claude/rules/*.md           → um arquivo por tópico extenso (testing.md, fanuc-gcode.md...)
.claude/skills/*/SKILL.md    → workflows com assets, sob demanda
.claude/settings.json        → hooks do time (git)
.claude/settings.local.json  → hooks/config pessoais (fora do git)
```

**Ações:**
1. Tópico que sozinho passaria de ~30-40 linhas no raiz → vira arquivo em `.claude/rules/`.
2. Garantir que `.gitignore` cobre `CLAUDE.local.md` e `.claude/settings.local.json`; senão, adicionar.
3. Monorepo: regras de subpasta (`flownc/core/`, `flownc/ui/`) viram `CLAUDE.md` filho na pasta, em vez de inchar o raiz.

### GATE 2
- PASS: layout definido, sem regra duplicada em dois lugares.
- FAIL: Mestre não confirmou a divisão de tópicos grandes → uma pergunta rápida antes de criar arquivos.

---

## FASE 3 — REESCRITA E LIMPEZA (modelo avançado)

> **Backup obrigatório antes de começar:** commitar o estado atual ou salvar cópia `.bak` do CLAUDE.md. As Fases 3 e 4 reescrevem por cima — se um corte se revelar errado, dá pra voltar.

**Padrões de redação (toda linha mantida):**
- Específica e testável, não aspiracional ("Server components por padrão; client só quando necessário", não "código limpo").
- Explicar o **porquê** quando não é óbvio — ajuda o Claude a generalizar em casos de borda.
- Seções convencionais: `Commands`, `Structure`, `Conventions`, `Testing`, `Workflow`.
- Máximo 3 níveis de heading.
- `IMPORTANT:`/`YOU MUST` só nas 2-3 regras mais críticas — se tudo é importante, nada é.

**Metas de tamanho (por arquivo, não somado):**
- `CLAUDE.md` raiz: **custo real** (linhas + o que os `@imports` puxam) alvo < 150 linhas-equivalentes, teto rígido 200.
- `.claude/rules/*`: sem limite rígido; acima de 150 linhas, considerar dividir por subtópico.

**Ações:**
1. Reescrever o raiz só com o que ficou "MANTÉM", aplicando os padrões.
2. Mover conteúdo classificado para `.claude/rules/<topico>.md`.
3. Mover preferências pessoais para `CLAUDE.local.md`.
4. No raiz, adicionar referências "Read when":
   ```
   ## Referências
   - Regras de G-code/Fanuc: `.claude/rules/fanuc-gcode.md` — ler ao mexer em geração/parsing de CNC
   ```

### GATE 3
- PASS: raiz reescrito, dentro da meta, sem conteúdo duplicado.
- FAIL: raiz ainda passa de 200 → voltar à Fase 2 e mover mais para `.claude/rules/`.

---

## FASE 4 — CRIAÇÃO DE ARQUIVOS FALTANTES (modelo pequeno)

Só para o que a Fase 0 reportou como inexistente.

**Ações:**
1. Se `CLAUDE.md` não existir: **não aceitar `/init` cru.** Gerar rascunho com `/init`, depois aplicar Fases 1 e 3 sobre ele antes de dar como pronto.
2. `.claude/rules/` inexistente mas necessária → criar pasta e arquivos da Fase 2.
3. `CLAUDE.local.md` inexistente com conteúdo pessoal → criar e garantir no `.gitignore`.
4. `.claude/skills/` inexistente com candidatos → criar `.claude/skills/<nome>/SKILL.md` com o conteúdo migrado.

### GATE 4
- PASS: todos os arquivos da Fase 2 existem com conteúdo correto.
- FAIL: falha ao criar algum (permissão/path) → reportar, não seguir para hooks com estrutura incompleta.

---

## FASE 5 — INSTALAÇÃO DE HOOKS (modelo pequeno)

Para toda regra classificada como HOOK na Fase 1.

**Ações:**
1. Escolher o evento: `PostToolUse` (matcher `Write|Edit`) = format/lint após editar; `PreToolUse` (matcher `Bash`) = bloquear comando perigoso (`rm -rf`, `git push --force`); `SessionStart` = injetar contexto (status git, TODOs).
2. Escrever em `.claude/settings.json` (time) ou `settings.local.json` (pessoal).
3. Validar o JSON antes de salvar (JSON inválido quebra hooks em silêncio).
4. Testar cada hook novo com um caso mínimo.

### GATE 5
- PASS: hooks instalados, JSON válido, e cada hook testável passou um teste manual.
- FAIL: JSON inválido ou hook falhou no teste → corrigir.
- **Exceção:** hook não testável na hora (ex: `SessionStart`) → marcar "instalado, não verificado", avisar o Mestre, e o gate passa. Não travar por falta de forma de testar.

---

## FASE 6 — VALIDAÇÃO FINAL (modelo intermediário)

**Checklist:**
- [ ] `CLAUDE.md` raiz < 200 (idealmente <150), contando o custo dos `@imports`
- [ ] Nenhuma regra aspiracional/vaga restante
- [ ] Nenhum conteúdo duplicado entre `CLAUDE.md`, `.claude/rules/` e `CLAUDE.local.md`
- [ ] `.gitignore` cobre `CLAUDE.local.md` e `.claude/settings.local.json`
- [ ] Hooks instalados e testados (ou marcados "não verificado") para toda regra que precisa de garantia 100%
- [ ] Seções convencionais, máximo 3 níveis de heading
- [ ] Referências "Read when" para todo `.claude/rules/*.md` criado
- [ ] Monorepo: `CLAUDE.md` filhos não duplicam o raiz

**Ação final:** resumo curto no chat — o que foi cortado, o que foi movido e para onde, o que foi criado, quantos hooks, tamanho final do raiz.

### GATE 6 (aprovação final)
- PASS: todo o checklist confirmado.
- FAIL: qualquer item pendente → protocolo fica aberto até resolver.

---

## ANEXO A — Perguntas-padrão da fase interativa (Fase 1)

AskUserQuestion, **em lote**, só para itens genuinamente ambíguos:

1. "Esta regra [citar] ainda reflete o projeto hoje, ou é resquício antigo?" → Ainda vale / Desatualizada, cortar / Não sei, mantém por segurança
2. "Esta instrução [citar] precisa disparar 100% das vezes (hook) ou é preferência de estilo (CLAUDE.md)?" → Sempre, sem exceção / Depende do contexto / Não sei, você decide
3. "Este conteúdo [citar] é só seu, ou o time/outros agentes também precisam ver?" → Só eu (local) / Compartilhado (CLAUDE.md ou rules/)

**Regra de uso:** nunca perguntar sobre cortes óbvios (inferível do código, claramente aspiracional). Só quando a resposta depende de contexto fora do código e do histórico.

---

## MANUTENÇÃO CONTÍNUA

Sinais de que vale reexecutar:
- Claude ignora repetidamente uma regra do arquivo → arquivo bloated → reexecutar Fases 1 e 3.
- Claude pergunta algo já respondido no arquivo → fraseado ambíguo → reexecutar Fase 3 na regra afetada.
- Projeto cresceu (novo módulo/subsistema) → reexecutar a partir da Fase 0 nesse escopo.

Cadência: revisar a cada marco relevante (não em intervalo fixo), tratando `CLAUDE.md` como código — mudanças passam por revisão, não se acumulam.
