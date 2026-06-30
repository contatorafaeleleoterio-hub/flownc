# PROTOCOLO DE EXECUÇÃO EM LOOP — FlowNC Refatoração Visual (Aprimorado)

> **Instruções para o agente:** Este documento é o protocolo de execução. O plano detalhado de implementação está no arquivo externo `c:\Users\USUARIO\.claude\plans\liste-todos-os-itens-rustling-kahn.md` (ou equivalente em `docs/_canonico/`). Você deve executar esse plano **exatamente como está escrito**, na ordem definida, usando este protocolo como mecanismo de controle de loop, resiliência e registro. Não modifique o plano. Execute-o.

---

<agent_rules>
Concise execution mode. No affirmations, no preamble, no meta-commentary.
Report only: action taken, result, next step.
Skip explanations unless a step FAILS.
Expert context assumed. No hand-holding.
</agent_rules>

---

## 1. Objetivo do Loop

Executar **todas as fases do plano de refatoração visual** (`Fase 0 → Fase 1 → Fase 2 → Fase 3`) do FlowNC de forma iterativa, contínua e autônoma, sem interrupções, até que **todos os critérios de aceite de todas as fases sejam satisfeitos simultaneamente**.

**Estado final desejado:**
- Design System atualizado para `v2.4.0` (em `03-DESIGN-SYSTEM.html` e `04-DESIGN-SYSTEM.md`), com todos os componentes renderizando corretamente.
- `01-PAINEL-CONTRATO-VISUAL.html` com os 13 itens corrigidos, sem erros de console.
- Proposta OpenSpec de backend redigida e salva em `c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\openspec\specs\seletor-maquina-backend.md`.
- Suite de testes Python e baseline visual (`visual_check.py`) 100% verdes, zero erros novos no mypy e ruff, e app inicializando normalmente.

---

## 2. Pré-condições de Início

Antes de iniciar o loop, verifique **todos** os itens abaixo. Se qualquer um falhar, resolva-o antes de prosseguir:

- [ ] Os arquivos canônicos estão acessíveis nos caminhos definidos na seção 4 do plano.
- [ ] O venv do projeto está funcional: `flownc\.venv\Scripts\python.exe --version` retorna sem erro.
- [ ] `pytest`, `mypy` e `ruff` estão instalados no venv.
- [ ] Backup inicial via Git/cópia física criado para cada arquivo canônico que será editado.
  - Reversão rápida recomendada: `git checkout -- <caminho-do-arquivo>` ou `git restore <caminho-do-arquivo>`
  - Nomenclatura dos backups locais: `arquivo.bak.ciclo-1-tentativa-1`
    - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html.bak.ciclo-1-tentativa-1`
    - `docs/_canonico/03-DESIGN-SYSTEM.html.bak.ciclo-1-tentativa-1`
    - `docs/_canonico/04-DESIGN-SYSTEM.md.bak.ciclo-1-tentativa-1`
- [ ] A baseline de QA capturada e salva em `docs/operacional/baseline-qa.txt` antes de qualquer modificação.

---

## 3. Estado Persistente do Loop (`loop-state.json`)

> ⚠️ **A memória do loop NÃO é mantida no contexto da sessão.** Se a sessão cair ou o contexto for resetado, o estado oficial do loop é o arquivo `docs/_canonico/loop-state.json` no repositório. O agente deve **ler esse arquivo no início de cada ciclo** e **gravá-lo imediatamente após cada ação concluída**.

### 3.1 Inicialização

Se o arquivo `docs/_canonico/loop-state.json` não existir, criá-lo com o conteúdo padrão antes de qualquer outra ação.

### 3.2 Regras de leitura e escrita

- **Ler** `loop-state.json` é a **primeira ação** de cada ciclo, antes de qualquer planejamento.
- **Gravar** `loop-state.json` é a **última ação** após cada item ou fase concluída — nunca acumular mudanças para gravar em lote.
- Em caso de inconsistência entre o estado do arquivo e o estado real dos arquivos no disco (ex.: arquivo HTML já modificado mas `loop-state.json` diz `pendente`), o estado do **disco prevalece**. Inspecione o arquivo, atualize o `loop-state.json` e prossiga.
- O arquivo `loop-state.json` **não é um arquivo canônico do projeto** e não deve ser incluído em commits de produção.

### 3.3 Campos de sub-estado por item (Fase 1)

Cada item da Fase 1 possui seu próprio sub-estado dentro de `fases.fase_1.itens`. Os valores válidos para `status` são: `pendente`, `em_andamento`, `aprovado` ou `impasse`.
Quando um item atingir `aprovado`, **não reprocessá-lo** em ciclos futuros, mesmo que a fase inteira seja reiniciada.

---

## 4. Estrutura do Loop Externo

O loop externo envolve **o plano inteiro**. Se qualquer fase falhar seus critérios de aceite, o loop retorna ao início da fase que falhou (não ao início do plano inteiro), tenta corrigir, e reavalia.

```
ENQUANTO (não todas as fases com status APROVADO):

    Executar Fase 0
    Avaliar Fase 0
    SE Fase 0 REPROVADA → aplicar fallback do plano (namespace .ds-v24-*) → reiniciar Fase 0

    Executar Fase 1
    Avaliar Fase 1
    SE Fase 1 REPROVADA → restaurar backup/git checkout → reiniciar Fase 1

    Executar Fase 2
    Avaliar Fase 2
    SE Fase 2 REPROVADA → revisar e reescrever o documento → reiniciar Fase 2

    Executar Fase 3
    Avaliar Fase 3
    SE Fase 3 REPROVADA → aplicar fallback/correção → reiniciar Fase 3

FIM → Entregar relatório de conclusão
```

---

## 5. Ciclo de Execução por Fase

Para cada fase, execute rigorosamente as quatro etapas abaixo:

### Etapa A — Planejar

1. **Leia `docs/_canonico/loop-state.json`** e identifique o `ciclo_atual`, `fase_atual` e o status de cada item.
2. Leia **na íntegra** a seção correspondente do plano externo para a fase atual.
3. Garanta que as **Pré-condições** da fase estejam satisfeitas.
4. **Para a Fase 1:** identifique o primeiro item com `status != "aprovado"` em `fases.fase_1.itens`.
5. Identifique qualquer entrada em `erros_conhecidos` no `loop-state.json`.
6. Defina o próximo passo mais urgente e **atômico** a executar.
7. Atualize `fases.faseX.status` para `"em_andamento"` e grave `loop-state.json` antes de iniciar a Etapa B.

---

### Etapa B — Executar

1. Execute **apenas** as ações descritas na fase atual do plano, na ordem exata definida.
2. Não antecipe ações de fases futuras.
3. Não tome decisões de design não descritas no plano — todas as decisões de design estão fechadas na seção 6 do plano.
4. Para edições em HTML/CSS: edite apenas os elementos descritos. Não refatore estrutura não relacionada.
5. Para edições em documentação Markdown: siga o formato e a estrutura já existente no arquivo de destino.
6. **Para a Fase 1:** após concluir cada item individualmente, atualize imediatamente `fases.fase_1.itens.item_N.status` para `"aprovado"` (se passou) ou incremente `tentativas` e registre o erro (se falhou). Grave `loop-state.json` antes de avançar ao próximo item.

---

### Etapa C — Avaliar

Após executar todas as ações da fase, verifique **cada critério de aceite** definido no plano para aquela fase:

#### Checklist de Avaliação — Fase 0 (Design System)

- [ ] `docs/_canonico/03-DESIGN-SYSTEM.html` abre no navegador sem erros.
- [ ] Componente `.machine-select` renderiza nos estados: normal, hover, focus, dropdown aberto.
- [ ] Componente `.tabs-wrap` renderiza com quebra fluida de linha em viewport reduzido (`flex-wrap: wrap`).
- [ ] Componente `.sbnav-toggle-composite` renderiza com ícone e rótulo.
- [ ] Componentes `.btn-rowedit` e `.btn-rowdel` renderizam com ícone + texto.
- [ ] Componente `.tb-ic` catalogado e documentado.
- [ ] Modal de snippet e estado de gerenciamento da `.snippanel` (classe `.managing`) renderizam corretamente.
- [ ] Grid `.exphead`/`.exprow` sem área vazia.
- [ ] `.model-select` e variantes `.drawer-rail`/`.drawer-tab` documentados.
- [ ] Versão do DS atualizada para `2.4.0` em `docs/_canonico/04-DESIGN-SYSTEM.md`.
- [ ] Nenhuma decisão visual deixada em aberto para a Fase 1.

**Resultado:** `APROVADO` se todos os itens marcados / `REPROVADO` se qualquer item falhar.

---

#### Checklist de Avaliação — Fase 1 (Contrato Visual)

- [ ] **Item 1:** Dropdown `.machine-select` presente na `.topbar__folder` com máquina ativa inicial "Torno Nardini".
- [ ] **Item 2:** Rótulo `.zone-label` "EDITOR DE LOTE" removido da visualização da tela de lote.
- [ ] **Item 3:** Abas Substituir/Inserir/Renomear/Remover usando `.tabs-wrap` com flex-wrap funcional.
- [ ] **Item 4:** Rail direito exibe apenas ícones funcionais, sem textos visíveis (ex.: display none ou font size 0 nos rótulos textuais).
- [ ] **Item 5:** `.model-select` e botão salvar modelo posicionados no compositor, abaixo de DE:/PARA: e acima do botão principal de adicionar edição.
- [ ] **Item 6:** Botão importador da toolbar usa `.btn.ghost`.
- [ ] **Item 7:** Botão de recolher menu usa `.sbnav-toggle-composite` com rótulo dinâmico ("Recolher menu" / "Expandir menu").
- [ ] **Item 8:** Colunas de ação da tabela Explorer usam botões compostos ícone + texto (`.btn-rowedit` e `.btn-rowdel`).
- [ ] **Item 9:** Botão Executar usa `.btn.cta` com altura `56px` (`--h-cta: 56px`).
- [ ] **Item 10:** Grid `.exphead`/`.exprow` redimensionado e ajustado, sem coluna vazia.
- [ ] **Item 11:** Botão `.tb-ic` de bug no header (lado do ajuda) com tooltip "Em breve".
- [ ] **Item 12:** Engrenagem no rodapé do `.toolrail` alterna classe `.managing` na `.snippanel` via JS (exibindo stubs de ação de gerenciar snippets).
- [ ] **Item 13:** Contagem de programas removida da toolbar e inserida no `.resumo-bar` com `id="wt-count"`.
- [ ] Zero erros de console JavaScript em todas as interações simuladas.
- [ ] Arquivo `01-PAINEL-CONTRATO-VISUAL.html` abre e funciona localmente em browsers modernos.

**Resultado:** `APROVADO` se todos os itens marcados / `REPROVADO` se qualquer item falhar.

---

#### Checklist de Avaliação — Fase 2 (OpenSpec Backend)

- [ ] Documento de proposta OpenSpec criado no caminho definitivo do repositório: `c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\openspec\specs\seletor-maquina-backend.md`.
- [ ] Documento cobre: estrutura de pastas por máquina em `data/maquinas/`.
- [ ] Documento cobre: sincronização CRUD de snippets com `library_store.py`.
- [ ] Documento cobre: lógica de chaveamento ao alternar máquina ativa.
- [ ] Documento cobre: estratégia de migração de `library.json` e `settings.json` para estrutura isolada.
- [ ] Nenhum código Python de backend foi alterado.

**Resultado:** `APROVADO` se todos os itens marcados / `REPROVADO` se qualquer item falhar.

---

#### Checklist de Avaliação — Fase 3 (QA & Validação Visual)

> **Critério de isolamento obrigatório:** Antes de executar `mypy` e `ruff`, capture uma baseline rodando as ferramentas **no estado anterior às mudanças desta execução**. Erros que existiam na baseline são classificados como `pré-existentes` e devem ser **registrados em `loop-state.json` como `fora_de_escopo`**. O agente **não deve tentar corrigir erros pré-existentes**. Apenas erros **novos** são responsabilidade desta execução.

- [ ] **Baseline capturada:** `mypy` e `ruff` executados antes das mudanças e resultado salvo em `docs/operacional/baseline-qa.txt`.
- [ ] **Atualização da Baseline Visual:** Rodar a regeração da baseline de imagens para o script de comparação visual após concluir e validar manualmente a Fase 1:
  ```powershell
  flownc\.venv\Scripts\python.exe flownc/tools/visual_check.py baseline
  ```
- [ ] **Validação Visual com o Teste de Regressão:**
  ```powershell
  flownc\.venv\Scripts\python.exe flownc/tools/visual_check.py check
  ```
  → Deve retornar `0` (Todos os estados batem com a baseline).
- [ ] **Testes de Integração:**
  ```powershell
  flownc\.venv\Scripts\python.exe -m pytest flownc/tests/
  ```
  → 100% dos testes passando, zero falhas **novas** (comparado à baseline).
- [ ] **Análise Estática de Código:**
  ```powershell
  flownc\.venv\Scripts\python.exe -m mypy flownc/ --ignore-missing-imports
  flownc\.venv\Scripts\python.exe -m ruff check flownc/
  ```
  → Zero erros **novos** (ausentes na baseline).
- [ ] Erros pré-existentes registrados como `fora_de_escopo` em `loop-state.json` e **não bloqueiam aprovação**.
- [ ] App FlowNC inicializa normalmente com o contrato visual atualizado (executando `flownc\.venv\Scripts\python.exe flownc/main.py`).
- [ ] QWebEngine renderiza `01-PAINEL-CONTRATO-VISUAL.html` sem distorções.
- [ ] Relatório de auditoria salvo em `docs/operacional/RELATORIO-AUDITORIA-VISUAL.md`.

**Resultado:** `APROVADO` se todos os itens marcados / `REPROVADO` se qualquer item falhar.

---

### Etapa D — Decidir

Após avaliar, aplique a lógica de decisão abaixo:

```
SE todos os checklists APROVADOS:
    → Encerrar o loop
    → Executar a Seção 7 (Relatório Final)

SE Fase 0 REPROVADA:
    → Aplicar o fallback do plano: isolar novos estilos sob `.ds-v24-*`
    → Registrar erro específico em `loop-state.json` (campo `erros_conhecidos`)
    → Reiniciar Fase 0 (Etapa A)
    → Não avançar para Fase 1

SE Fase 1 REPROVADA:
    → Aplicar o fallback do plano: usar git checkout/git restore ou restaurar backup e reimplementar itens incrementalmente
    → Atualizar `loop-state.json` com o item específico que falhou e incrementar `tentativas`
    → Reiniciar Fase 1 a partir do primeiro item com status diferente de `aprovado`
    → Não avançar para Fase 2

SE Fase 2 REPROVADA:
    → Identificar qual seção do documento OpenSpec está incompleta
    → Atualizar `loop-state.json` com a causa
    → Completar apenas a seção faltante
    → Reavaliar Fase 2

SE Fase 3 REPROVADA:
    → SE falha em pytest/mypy/ruff/visual_check:
        Identificar o arquivo e linha do erro
        Verificar se o erro existia na baseline (`docs/operacional/baseline-qa.txt`)
        SE pré-existente: registrar como `fora_de_escopo` em `loop-state.json` e não corrigir
        SE novo: reverter apenas a mudança que causou o erro, atualizar `loop-state.json`, retestar

    → SE falha visual no QWebEngine:
        Reverter a classe CSS ou JS que causou distorção
        Atualizar `loop-state.json`
        Reiniciar validação visual

    → SE múltiplas falhas simultâneas:
        Corrigir na ordem: pytest → visual_check → mypy → ruff → visual
        Não tentar corrigir todas ao mesmo tempo
```

**Limite de tentativas por item:** Se um mesmo item falhar **3 vezes consecutivas** com estratégias diferentes registradas no `loop-state.json`, o agente **não deve tentar uma quarta vez**. Deve:

1. Marcar o item como `"impasse"` em `loop-state.json`.
2. Gerar o arquivo `docs/operacional/IMPASSE-[FASE]-[ITEM]-ciclo[N].md`.
3. **Continuar a execução dos itens restantes** da fase que não estejam em impasse.
4. Ao final da fase, se houver itens em impasse, reportar o conjunto de arquivos `IMPASSE-*.md` e aguardar decisão humana antes de avançar à fase seguinte.

---

## 6. Registro Obrigatório entre Iterações

Após cada item concluído (Fase 1) ou após cada fase concluída (demais fases), grave imediatamente uma nova entrada no array `historico` de `docs/_canonico/loop-state.json`.

**Schema compacto — uma string por entrada:**

```
"[C:N][F:X][I:N] OK|FALHA | feito: [ação em 1 linha] | pendente: [próximo em 1 linha] | erro: [causa em 1 linha ou null]"
```

**Prefixos:**
- `C:N` — ciclo atual
- `F:X` — fase (0, 1, 2, 3)
- `I:N` — número do item para Fase 1; `fase` para fases sem sub-itens

---

## 7. Relatório Final de Conclusão

Quando **todos os critérios de aceite de todas as fases** estiverem `APROVADO`, gere o relatório final e salve em `docs/operacional/RELATORIO-CONCLUSAO-LOOP.md`.

---

## 8. Princípios de Conduta do Agente

**0. (token economy):** Output the minimum necessary to log state and advance the loop. Verbose output is a loop cost, not a quality signal.
1. **Não assumir que a primeira execução é suficiente.** Sempre avaliar antes de avançar.
2. **Executar o plano como está.** Não reinterpretar, não simplificar, não omitir itens.
3. **Cada falha é informação.** Registrar a causa técnica exata, não apenas "falhou".
4. **Corrigir cirurgicamente.** Não refatorar código não relacionado ao item com falha.
5. **O loop termina pelo critério, não pelo esforço.** Não encerrar por "parecer completo".
6. **Controle de versão e backups são sagrados.** Use `git restore` para reversões limpas, e mantenha cópias de backup se necessário.
7. **Impasse tem limite.** Três tentativas fracassadas no mesmo item = gerar `IMPASSE.md` e continuar os outros itens.
