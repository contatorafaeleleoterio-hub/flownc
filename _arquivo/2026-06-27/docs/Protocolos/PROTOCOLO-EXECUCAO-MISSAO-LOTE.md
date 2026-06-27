# Protocolo de Execução da Missão: Lote Fiel ao Contrato

Este protocolo estabelece o fluxo de trabalho cíclico e iterativo que cada assistente IA subsequente deve seguir para revisar, encontrar divergências, corrigir erros, validar, documentar e encerrar a sessão durante a implementação da sincronização da tela de Lote com o mockup canônico.

---

## 1. Diretriz de Entrada e Inicialização da Sessão

Ao iniciar sua execução, você deve seguir este checklist inicial sem exceções:
1. **Leitura Restrita de Contexto:** Leia apenas o arquivo `AGENTS.md` (regras gerais), `HANDOFF.md` (ponto de parada da sessão anterior) e `docs/_canonico/02-CONTEXTO-FLOWNC.md` (fonte da verdade).
2. **Leitura da Missão:** Abra o plano de missão localizado em:
   ```
   docs/planos/MISAO-SISTEMA-FIEL-AO-CONTRATO.md
   ```
3. **Mapeamento de Estado Atual:** Execute o aplicativo e abra o mockup lado a lado para entender visualmente o que já foi implementado e o que resta fazer:
   - Executar aplicativo: `.venv\Scripts\python.exe -m flownc`
   - Abrir mockup: `Start-Process "docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html"`
4. **Foco Inicial de Ação:** A sua primeira e principal atividade após a análise inicial deve ser **executar o plano de missão** (`MISAO-SISTEMA-FIEL-AO-CONTRATO.md`) etapa por etapa, conforme detalhado no plano de mudanças propostas.
5. **Resumo de Inicialização:** Apresente em até 3 linhas onde o assistente anterior parou e qual será a sua ação imediata para dar andamento ao plano.


---

## 2. Roteiro Cíclico de Auditoria (Encontrar Erros)

Cada iteração de desenvolvimento deve auditar os seguintes pontos críticos contra o mockup:

* **Estrutura Vertical:**
  - O painel inferior com cartões soltos ou seção "Lote vazio" foi completamente removido da tela Lote?
  - A tabela de programas (`ProgramListV4`) ocupa 100% da altura disponível abaixo do cabeçalho e da barra de ferramentas?
* **Chips e Interação Inline:**
  - Os chips na linha de cada programa (Substituir, Inserir, Renomear, Remover) mudam para o cursor de clique (`PointingHand`) no hover e possuem efeito visual interativo?
  - Clicar em um chip expande a gaveta inline `.exprow-expand` diretamente abaixo da linha do arquivo correspondente?
  - A gaveta exibe de forma clara e estilizada os detalhes da edição, as ações rápidas ("Editar", "Excluir") e os avisos de conflito caso existam?
* **Sincronismo de Alterações:**
  - Quando uma ação é criada ou editada no Compositor superior, ela reflete imediatamente nos chips e na gaveta do programa selecionado?
  - Ao excluir uma edição pela gaveta inline, a alteração é removida da memória e o chip desaparece instantaneamente?

---

## 3. Diretrizes de Correção de Código (Consertar)

Ao efetuar alterações no código para corrigir as divergências estéticas ou funcionais:
* **Fidelidade de Cores e Alturas:** Use exclusivamente os tokens definidos no design system (`theme.py` ou `style.qss`).
* **Validação de Sintaxe e Estilo:** Antes de testar funcionalmente, rode:
  ```powershell
  .venv\Scripts\ruff check flownc/
  .venv\Scripts\mypy flownc/
  ```
  Corrija qualquer erro de tipagem ou lint que possa travar execuções ou pipelines futuros.

---

## 4. Validação de Regressões (Testar)

Após efetuar qualquer correção de código, você deve rodar obrigatoriamente a suíte de testes automatizados para garantir que nenhuma funcionalidade existente foi corrompida:
```powershell
.venv\Scripts\python.exe -m pytest
```
* **Status Esperado:** 100% dos testes verdes.
* Se os testes quebrarem devido à alteração no layout da tela de Lote, adapte os testes de UI correspondentes para refletir a nova estrutura de chips e remoção do painel inferior.

---

## 5. Documentação e Fechamento (Documentar e Encerrar)

Antes de encerrar o seu turno para passar a vez ao próximo assistente, execute rigorosamente os seguintes passos:

1. **Documentar Mudanças:**
   - Se aplicável, adicione um sumário das correções efetuadas no histórico operacional ou crie/atualize o walkthrough em `docs/operacional/` ou no diretório de artefatos.
2. **Atualizar Contexto Canônico:**
   - Se alguma decisão de design ou padrão de código novo foi introduzido, registre de forma sintética em:
     ```
     docs/_canonico/02-CONTEXTO-FLOWNC.md
     ```
3. **Escrever Handoff da Sessão:**
   - Atualize o arquivo `HANDOFF.md` na raiz do projeto (máximo de 20 linhas). Descreva claramente:
     - **Feito:** O que você revisou, encontrou de erro e consertou.
     - **Onde Parou:** O estado atual exato do código e da interface.
     - **Próximo Passo:** A instrução clara e direta do que o próximo assistente deve auditar ou codificar imediatamente.
4. **Persistência no Controle de Versão:**
   - Adicione e faça o commit das suas alterações no Git local:
     ```powershell
     git add .
     git commit -m "feat/fix: [breve descrição do que foi revisado/corrigido]"
     ```
5. **Mensagem de Saída:**
   - Responda ao usuário com um resumo de 2 a 3 linhas indicando as alterações concluídas e confirmando que o handoff e o commit foram realizados com sucesso.
