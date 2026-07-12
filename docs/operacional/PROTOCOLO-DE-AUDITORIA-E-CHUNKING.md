# PROTOCOLO DE AUDITORIA DE CONTEXTO E CHUNKING DE EXECUÇÃO

> **Gatilho:** "auditar o contexto do plano" · "rodar protocolo de chunking" · "avaliar peso e quebra do plano".
> **Entrada:** o plano de execução bruto ou roteiro de tarefas (ex.: `PLAN.md`, `03-DECISOES-PAINEL.md`, ou um conjunto de `ITEM-NN.md`) e a lista dos arquivos-alvo.
> **Saída:** relatório técnico de auditoria de contexto com estimativa exata de tokens, divisão em sessões isoladas (chunking), regras de transição de check-in/check-out e indicação formal do modelo LLM mais adequado.
> **Quando usar:** sempre **antes** de iniciar a codificação ou execução de um plano complexo, especialmente quando envolver arquivos monólitos (como contratos HTML/JS >150 KB) ou múltiplos módulos interdependentes.

---

## 0. Princípios (Lei da Tokenização Consciente)

1. **Prevenção da Fadiga de Contexto (Needle in a Haystack):** Mesmo em modelos com janela de longo contexto (1M+ tokens), a precisão sintática fina (fechamento de chaves JS, tags HTML, regras CSS) e a fidelidade a instruções globais (`AGENTS.md`) degradam significativamente quando o volume de leitura e histórico de diffs ultrapassa 200.000 tokens na mesma sessão.
2. **Margem de Segurança de Raciocínio (30% Livre):** Todo planejamento de sessão deve reservar **pelo menos 30% a 35% do teto operacional de alta precisão (~180.000 tokens totais)** exclusivamente para o Chain of Thought (CoT), geração de blocos de substituição e verificação visual/testes.
3. **Sessões Isoladas com Fim Declarado:** Um plano longo nunca é executado em uma única conversa sem fim. Ele deve ser dividido em *chunks* contíguos com metas de verificação e encerramentos claros, evitando acúmulo de lixo de contexto.
4. **Precisão sobre Especulação:** Os pesos dos arquivos são calculados com base no tamanho físico real em bytes (`list_dir` / `view_file`), usando a taxa média de **1 token ≈ 3,7 a 4,0 bytes** para código-fonte e documentação técnica.

---

## 1. Etapa 1: Análise de Peso do Projeto

Antes de traçar o chunking, o agente deve auditar os arquivos envolvidos no plano:

1. **Levantamento por Camadas do Workspace:**
   - **Camada Canônica / Contratos (`docs/_canonico/`):** Arquivos de leitura frequente ou obrigatória (`02-CONTEXTO-FLOWNC.md`, `01-PAINEL-CONTRATO-VISUAL.html`, `03-DESIGN-SYSTEM.html`).
   - **Camada de Frente / Plano (`docs/PLANEJAMENTO/` ou `docs/experimento-explorer/`):** Os roteiros de tarefas e especificações ativas.
   - **Camada de Aplicação (`flownc/` ou mockups ativos):** Os arquivos de código-fonte que serão inspecionados ou modificados em loops de diff.
2. **Tabela do Top 5 Arquivos Mais Pesados:**
   - Listar explicitamente os 5 arquivos com maior consumo de tokens que constam no escopo do plano, alertando sobre arquivos **>100 KB (>25.000 tokens)** que precisem de leituras ou edições parciais por `grep_search`.

---

## 2. Etapa 2: Determinação dos Critérios de Quebra (Chunking)

O agente deve avaliar a complexidade das tarefas pendentes e agrupá-las em **Sessões de Execução** coerentes:

1. **Capacidade Ideal de Carga por Sessão:**
   - **Arquivos Monólitos / HTML-como-UI (>200 KB):** Limitar a **2 ou no máximo 3 atividades contíguas** por sessão (~60.000 a 80.000 tokens de processamento e diffs somados).
   - **Módulos Backend / Python Isolados (<50 KB):** Limitar a **3 a 5 tarefas** relacionadas por sessão, desde que os testes unitários (`pytest`) possam ser rodados ao fim do bloco sem regressão.
2. **Tabela de Planejamento de Chunks:**
   - Criar uma matriz clara mapeando `[Sessão N] ➔ [Itens/Tarefas Alvo] ➔ [Escopo Prático] ➔ [Complexidade/Tokens Estimados]`.
3. **Garantia de Independência:** Cada sessão deve terminar em um estado 100% testável e funcional (mockup funcional sem erros de console ou app local com testes 100% verdes). Nunca encerrar uma sessão com código quebrado ou meio implementado.

---

## 3. Etapa 3: Regras de Transição Entre Sessões (Check-out & Check-in)

Para garantir continuidade de longo prazo sem perda de contexto ou retrabalho de leitura:

### 3.1 Gatilho de Check-out (Encerramento Imediato da Sessão)
O agente deve parar de programar e solicitar o encerramento da conversa quando:
- O grupo de tarefas planejado para o *Chunk* daquela sessão for concluído e validado pelo usuário; **OU**
- O consumo total estimado da sessão atingir **180.000 tokens** ou ultrapassar **8 a 10 turnos de tool calls pesadas de edição/diff em arquivos grandes**.

### 3.2 Protocolo de Handoff e Resumo de Check-in
Ao acionar o Check-out, o agente executa obrigatoriamente duas ações:
1. **Atualizar `HANDOFF.md` (raiz):** Gravar em ≤20 linhas o status da frente, itens finalizados na sessão, variáveis/funções criadas, onde parou e qual o bloco exato da próxima sessão.
2. **Gerar o Bloco de "Check-in de Transição":** Entregar no chat um bloco Markdown formatado para que o usuário copie e cole como primeira mensagem da **Sessão Seguinte**. Esse bloco deve conter:
   - Resumo ultra-enxuto do estado anterior;
   - Nome das funções JS/Python e classes recém-criadas que a próxima sessão vai usar;
   - **Diretiva Estrita de Leitura (Gatilho de Economia de Tokens):** Instrução explícita dizendo quais arquivos o próximo agente DEVE ler (`AGENTS.md`, `CONTEXTO`, `HANDOFF`, e trechos parciais dos itens) e quais arquivos ele **NÃO DEVE** abrir inteiros para não poluir a janela.

---

## 4. Etapa 4: Recomendação e Seleção de Modelo no Antigravity

O agente avalia as características do plano e recomenda formalmente a variação de LLM mais adequada para a execução do chunking:

### Matriz de Decisão Institucional
- **Gemini 3.1 Pro (High) — 🥇 RECOMENDADO PARA FRENTES VISUAIS, MONÓLITOS E LÓGICA COMPLEXA:**  
  *Indicação:* Port visual de mockups, edições em monólitos HTML/JS >150 KB, motores de conferência CNC (G-code/WCS), sincronia de bridge Python/JS (`QWebChannel`) e refatorações onde a tolerância a regressão é zero.  
  *Justificativa:* Mantém atenção cirúrgica a regras de design system, classes CSS e chaves aninhadas sem alucinar ou truncar saídas.
- **Gemini 1.5 Pro — RECOMENDADO PARA PESQUISA BROAD-SCOPE E ANÁLISE DE GRANDES BASES:**  
  *Indicação:* Pesquisa de mercado, análise comparativa de mais de 15 arquivos simultâneos, curadoria e catalogação de acervos de imagem ou auditorias passivas de documentação.
- **Gemini Flash (1.5 / 2.0) — RECOMENDADO APENAS PARA TAREFAS ATÔMICAS E AUXILIARES:**  
  *Indicação:* Criação de scripts simples e isolados, formatação de tabelas, revisões ortográficas pontuais em markdown ou geração de stubs iniciais.  
  *Proibição:* **Nunca** recomendar ou usar para editar arquivos canônicos, mockups >100 KB ou arquivos core Python interdependentes.

---

## 5. Template Padrão de Relatório (Saída do Protocolo)

Sempre que este protocolo for acionado, o agente gera o seguinte relatório antes de pedir confirmação (`"pode seguir"`) para iniciar a Sessão 1:

```markdown
# Auditoria de Contexto e Chunking — Plano: <Nome do Plano>

## 1. Análise de Peso (Tokens Estimados)
| Camada / Arquivo Alvo | Tamanho (Bytes) | Tokens Estimados | Impacto / Estratégia de Leitura |
| :--- | :---: | :---: | :--- |
| `caminho/arquivo.ext` | ... KB | ~... tokens | ... |

**Top Arquivos Mais Pesados no Contexto:**
1. `caminho/arquivo1` (~... tokens)
2. `caminho/arquivo2` (~... tokens)

---

## 2. Critérios de Quebra (Chunking Otimizado — Margem 30% Livre)
- **Teto Operacional de Alta Precisão:** ~180.000 tokens/sessão.
- **Capacidade por Sessão:** <N> tarefas contíguas do roteiro.

| Sessão | Tarefas / Itens Alvo | Escopo Principal | Tokens Estimados |
| :---: | :--- | :--- | :---: |
| **Sessão 1** | Itens X e Y | ... | ~... tokens |
| **Sessão 2** | Itens Z e W | ... | ~... tokens |

---

## 3. Regras de Transição e Check-in
- **Gatilho de Corte:** Encerramento após conclusão do Chunk da sessão ou ao atingir 180k tokens.
- **Passagem de Bastão:** Atualização obrigatória do `HANDOFF.md` e emissão do Resumo de Check-in com restrição de leitura parciais.

---

## 4. Recomendação de Modelo Antigravity
- **Modelo Selecionado:** `Gemini 3.1 Pro (High)` (ou outro)
- **Justificativa Formal:** ...

---
*(Aguardando autorização: "pode seguir com a Sessão 1" para iniciar a codificação.)*
```
