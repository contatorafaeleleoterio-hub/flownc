# PROTOCOLO DE ANÁLISE, PLANO DE IMPLEMENTAÇÃO E VERIFICAÇÃO DE MELHORIAS

> **Gatilho:** "analisar e implementar as melhorias..." · "executar o protocolo de melhorias de UX..." · "diagnóstico e execução de melhorias...".
> **Entrada:** uma lista com 1 ou mais sugestões de melhorias (itens) com sua descrição original.
> **Saída:** um ciclo completo ordenado de diagnóstico arquitetural, plano, implementação sequencial e verificação pontual e integrada.

---

## 0. Pré-condição (verificar antes de começar)
Cada sugestão de melhoria (seja 1 item ou vários) precisa ter uma descrição original nítida (em arquivos `ITEM-0N-*.md` do projeto ou fornecida diretamente pelo Mestre). Se faltar a descrição detalhada de algum item, **parar e pedir esclarecimentos**. Nunca inferir requisitos a partir do histórico ou suposições genéricas.

---

## 1. Princípios
1. **Token Mínimo, Execução Sequencial:** O protocolo funciona por fases estritas. A Fase 1 (Análise) é puramente de leitura. A Fase 2 (Implementação) é de escrita, executada estritamente na ordem lógica de dependências. A Fase 3 (Verificação) garante que a qualidade e fidelidade visual sejam mantidas.
2. **Ancoragem em Código (`arquivo:linha`):** Toda afirmação sobre o código atual e as alterações propostas deve citar o arquivo e a linha ou bloco exato.
3. **Causa Raiz Marcada:** Classificar diagnósticos como **CONFIRMADA** (com evidência no código) ou **HIPÓTESE** (necessita de validação).
4. **Respeitar o Design System (DS) e Contrato Visual:** Seguir a regra inegociável **DS ↔ painel são espelhos**. Toda mudança de UI nasce primeiro no Design System (`docs/_canonico/03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`), é replicada no Contrato Visual (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`), e por fim integrada no app real (`flownc/`).
5. **Preservação de Funcionalidades:** Garantir regressão zero através de testes automatizados e validações manuais antes e após cada alteração.

---

## 2. Fase 1: Diagnóstico Técnico e Mapa de Dependências (Somente Leitura)
Antes de editar qualquer código, realizar a análise item a item de todas as melhorias propostas para entender o impacto global.

### A. O que LER (e o que NÃO ler)
- **Leitura recomendada:** `docs/_canonico/02-CONTEXTO-FLOWNC.md`, `HANDOFF.md`, e os arquivos de descrição originais dos itens.
- **Sob demanda:** `07-ARQUITETURA.md` (obrigatório se mexer com estados ou lógica CNC), `09-GUIA-INTERACOES.md`, `01-PAINEL-CONTRATO-VISUAL.html` e `03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md` (se mexer com componentes visuais), `06-PRD.md` / `08-DECISOES.md` (se precisar confirmar regras de produto).
- **Proibido:** Varredura global desordenada do repositório, consultas a arquivos fora do escopo do item ou na pasta `_descarte/`.

### B. Mapeamento de Dependências e Ordem de Desenvolvimento
Não tratar os itens como uma lista plana. Identificar:
- **Itens de Fundação Arquitetural:** Alterações de estado, persistência de dados ou separação de conceitos fundamentais (ex.: separar a seleção de tela de configurações acumuladas). **Devem ser resolvidos primeiro.**
- **Itens de Interface / Sintomas:** Alterações de layout ou interações que dependem ou são influenciadas por modificações de estado. **Devem ser implementados depois.**
- Traçar o **Mapa de Dependências** e determinar a **Sequência Global de Desenvolvimento** (a ordem ideal na qual a implementação ocorrerá).

### C. Análise Individual (Responder para cada item)
Para cada uma das melhorias propostas, detalhar no planejamento:
1. **Descrição do problema/objetivo.**
2. **Comportamento atual observado** (com `arquivo:linha`).
3. **Componentes envolvidos**.
4. **Arquivos envolvidos**.
5. **Estados envolvidos** (nome, localização, quem lê e quem escreve).
6. **Impactos previstos** nas três áreas: Área de Trabalho, Editor e Execução (declarar explicitamente se não se aplica a alguma delas).
7. **Dependências estruturais** com outros itens.
8. **Riscos técnicos e de regressão**.
9. **Necessidade de migração ou alteração arquitetural** (justificada).
10. **Melhorias adicionais** identificadas de forma pontual.
11. **Pontos a serem validados** pelo Mestre.

### D. Artefato de Planejamento
- Salvar a análise detalhada e a sequência de execução em um plano de implementação Markdown em:
  `docs/PLANEJAMENTO/ANALISE-<tema>-<AAAA-MM-DD>/PLANO-MELHORIAS.md`
- Apresentar o plano estruturado ao Mestre para alinhamento e autorização de escrita.

---

## 3. Fase 2: Implementação Ordenada (Modo de Escrita)
Após a autorização, a implementação deve ocorrer de forma sistemática e rigorosa, respeitando a sequência estabelecida na Fase 1.

### A. Fluxo de Trabalho (Ordem de Componentização)
Para cada melhoria a ser implementada, seguir a ordem lógica do fluxo de desenvolvimento do FlowNC:
1. **Design System:** Se houver novos componentes ou alterações visuais, criá-los ou editá-los primeiro em `docs/_canonico/03-DESIGN-SYSTEM.html` (e registrar em `04-DESIGN-SYSTEM.md`).
2. **Contrato Visual:** Implementar a alteração no mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` garantindo a conformidade e integridade com o Design System.
3. **Ponte de Comunicação (Bridge):** Atualizar `flownc/ui/web_bridge.py` adicionando slots, validadores ou métodos `@Slot` conforme definido em `07-ARQUITETURA.md` se houver necessidade de tráfego de dados.
4. **Lógica de Core / Backend:** Implementar no backend (`flownc/core/`) as alterações de estados, processamento e manipulação de arquivos necessários.
5. **Front-end do App:** Sincronizar o Javascript e o HTML de interface no app real.

---

## 4. Fase 3: Verificação e Validação (Testes e Medições)
A verificação deve ser contínua por item e integrada ao final de todas as implementações.

### A. Testes Automatizados
- Executar a suite de testes Python e PySide6 para validar o motor de regras e ponte de controle:
  ```powershell
  pytest flownc/tests/
  ```
- Executar os testes de QA reais baseados em fluxo de interface e interações para validar o app ponta a ponta:
  ```powershell
  flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py
  ```

### B. Verificação Manual e Fidelidade Visual
Para cada alteração realizada, validar de forma presencial e minuciosa:
1. **Área de Trabalho:** Funcionamento das edições, chips, seleção de lote, seletor de máquina e persistência.
2. **Editor:** Comportamento do editor individual, bolinha de alteração (dirty), atalhos, realce de sintaxe e comandos como salvar/desfazer.
3. **Execução:** Fluxo do verificador de programas CNC, logs de varredura e alertas.
4. **Fidelidade de Design:** Conferir lado a lado com o contrato visual `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` espaçamentos, cores (azul-estrutura vs laranja-ação), tipografia e comportamento de gavetas e animações.

---

## 5. O que NÃO fazer
- **NÃO** misturar a ordem de implementação (nunca codificar um item dependente antes de resolver seu item de fundação).
- **NÃO** aproximar o design (qualquer desvio de layout, cor ou tipografia em relação ao contrato é um bug visual grave).
- **NÃO** esquecer as referências de código (todas as decisões, análises e implementações devem referenciar as linhas exatas envolvidas).
- **NÃO** deixar de rodar os testes após cada item (isso previne acúmulo de bugs difíceis de rastrear).
- **NÃO** utilizar modais ou popups nativos do Chromium que quebrem os padrões visuais do Design System.

---

## 6. Checklist de Encerramento e Entrega
- [ ] O Mapa de Dependências foi criado e a Sequência Global de Desenvolvimento foi respeitada.
- [ ] A análise de cada item foi ancorada com referências de `arquivo:linha` e classificada (CONFIRMADA/HIPÓTESE).
- [ ] A implementação seguiu o fluxo correto: Design System ➔ Contrato Visual ➔ Ponte ➔ Core ➔ Interface App.
- [ ] Todas as três áreas (Área de Trabalho, Editor, Execução) foram testadas e validadas contra o contrato visual.
- [ ] A suíte completa de testes (`pytest` + `qa_agent_test.py`) retornou verde e com zero regressões.
- [ ] O relatório técnico do ciclo foi documentado em `docs/PLANEJAMENTO/` e o walkthrough de validação foi gerado mostrando o antes e depois.
- [ ] O arquivo `HANDOFF.md` foi atualizado com o status final do ciclo e os próximos passos.
