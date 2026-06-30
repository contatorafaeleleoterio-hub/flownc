# Plano de Execução: Refatoração Visual da Tela "Edições em Lote" e Seletor de Máquinas (Mockup/DS)

## 1. Objetivo
Este plano orienta a padronização e correção de 13 itens de interface (UI) na tela **Edições em Lote** do FlowNC e a introdução visual do **Seletor de Máquina**. O objetivo é alinhar a interface aos padrões do Design System, extinguir decisões abertas de design e preparar a interface visual para futuras implementações de backend, sem introduzir regressões técnicas no aplicativo.

## 2. Escopo
*   **Design System (`03-DESIGN-SYSTEM.html` e `04-DESIGN-SYSTEM.md`):** Revisão, criação, refinamento e documentação de todos os componentes necessários.
*   **Contrato Visual (`01-PAINEL-CONTRATO-VISUAL.html`):** Aplicação fiel das modificações visuais e simulação de interações através de stubs e animações em JavaScript.
*   **Integração no Web Shell (`flownc/ui/web_bridge.py`):** Modificações pontuais em JavaScript ou na ponte PySide apenas para manter a sincronização de elementos dinâmicos (como a contagem de programas no rodapé) e evitar falhas de console.

## 3. Fora de Escopo
*   **Persistência e Backend de Perfis por Máquina:** Nenhuma mudança na estrutura de pastas físicas (`data/maquinas/`), persistência em banco de dados, lógica do `Preset` ou migração real de configurações.
*   **CRUD real da biblioteca de snippets:** Nenhuma integração do modo de gerenciamento de snippets com o backend `library_store.py` ou persistência física em JSON.
*   **Novas integrações em Python:** Nenhuma nova lógica de bridge para persistir ações dos stubs criados nesta fase.
*   *Nota: Todas as funcionalidades complexas de backend listadas acima serão implementadas sob propostas do OpenSpec separadas após a aprovação desta base visual.*

## 4. Fontes de Verdade
Os caminhos locais e absolutos dos documentos oficiais do FlowNC são:
*   **Contrato Visual Aprovado:** `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html`
*   **Contexto Geral do Projeto:** `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\02-CONTEXTO-FLOWNC.md`
*   **Demonstração do Design System:** `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\03-DESIGN-SYSTEM.html`
*   **Especificações e Changelog do DS:** `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\04-DESIGN-SYSTEM.md`
*   **Arquitetura do Projeto:** `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\07-ARQUITETURA.md`

## 5. Ordem de Execução Obrigatória
Qualquer alteração deve seguir rigidamente o fluxo:
$$\text{Fase 0: Design System} \rightarrow \text{Fase 1: Contrato Visual} \rightarrow \text{Fase 2: Elaboração do OpenSpec Backend} \rightarrow \text{Fase 3: QA e Validação}$$

---

## 6. Decisões de Design Fechadas
Para evitar ambiguidades na execução, as seguintes decisões estão estabelecidas:
1.  **Seletor de Máquina (Item 1):** O topo exibirá um dropdown visual mockado. Máquina ativa inicial: **"Torno Nardini"**. Opções no menu dropdown: `"Torno Nardini"`, `"Centro Romi D800"` e a ação composto `"+ Adicionar máquina"` (que abre um modal stub visual). Nenhuma ação física em disco ou lógica de troca de perfil será implementada nesta leva.
2.  **Abas Substituir/Inserir/Renomear/Remover (Item 3):** Devem quebrar linha de forma fluida (`flex-wrap: wrap`) em telas de largura reduzida, substituindo a estrutura rígida de abas segmentadas por botões independentes de aba.
3.  **Duplicidade de Acessos ao Importador (Item 6):** **Mantêm-se ambos os acessos**: (a) Um botão secundário discreto com estilo `.btn.ghost` na toolbar de trabalho e (b) Um botão discreto apenas com ícone no rail direito com tooltip `"Adicionar programas"`. Ambos realizam a mesma ação visual (abrir importador).
4.  **Posição Exata de Modelos Salvos (Item 5):** O seletor de modelos salvos e o botão de salvar modelo serão posicionados dentro do compositor de edições (área esquerda), dispostos horizontalmente logo abaixo dos campos de entrada `"DE:"` e `"PARA:"` e acima do botão principal `"Adicionar edição aos arquivos"`.
5.  **Botão de Recolher o Menu Lateral (Item 7):** Será um botão composto contendo ícone e rótulo de texto. Rótulo dinâmico: exibir `"Recolher menu"` quando expandido, e `"Expandir menu"` quando recolhido.
6.  **Botão "Relatar bug" (Item 11):** Adicionado ao topo direito do header (ao lado do botão de Ajuda). Terá ícone de inseto/bug, tooltip `"Em breve"` e sem comportamento de ação.
7.  **Gerenciar paleta de snippets (Item 12):** O botão de engrenagem no rodapé do `.toolrail` ativará um modo visual de gerenciamento na `.snippanel`. No modo ativo, cada snippet listado exibirá ícones stubs de editar e excluir (sem ação real no disco). O cabeçalho da família exibirá o botão `"+ Adicionar snippet"` para simular a abertura de um modal visual stub de formulário.

---

## 7. Fases de Execução

### Fase 0: Revisão e Refinamento do Design System
#### Pré-condições
*   Leitura completa dos documentos `docs/_canonico/03-DESIGN-SYSTEM.html` e `docs/_canonico/04-DESIGN-SYSTEM.md`.
#### Ações
1.  **C1 (Seletor de Máquina):** Criar no DS (CSS e HTML) o componente `.machine-select` (dropdown) com estados normais, hover, focus e dropdown aberto, incluindo a opção de rodapé composto `"+ Adicionar máquina"`.
2.  **C2 (Abas com wrap):** Criar/ajustar a estrutura de abas independentes flexíveis no DS sob a classe `.tabs-wrap`, garantindo wrap adequado.
3.  **C3 (Botão de recolher menu composto):** Criar `.sbnav-toggle-composite` no DS contendo ícone e rótulo.
4.  **C4 (Botões de linha Editar/Excluir):** Criar variante de par de botões de tabela `.btn-rowedit` e `.btn-rowdel` que contenham ícone + texto ("Editar" e "Excluir").
5.  **C5 (Icon-button do header `.tb-ic`):** Catalogar e documentar o `.tb-ic` no DS.
6.  **C6 (CRUD visual de snippets):** Criar modal mockado de formulário de snippet e o estado visual de gerenciar para a paleta `.toolrail`/`.snippanel` no DS.
7.  **C7 (Grid da tabela Explorer):** Alterar `.exphead`/`.exprow` no CSS do DS para aproximar colunas, removendo a área vazia e definindo novas regras de flex/grid.
8.  **C8 & C9 (Documentação):** Catalogar o `.model-select` (34px) e as variantes do `.drawer-rail`/`.drawer-tab` no DS.
9.  **Versão do DS:** Atualizar a versão do DS para `2.4.0` e documentar as mudanças em `docs/_canonico/04-DESIGN-SYSTEM.md`.
#### Critérios de Aceite
*   Ao abrir `docs/_canonico/03-DESIGN-SYSTEM.html` no navegador, todos os componentes acima renderizam perfeitamente nos estados normal/hover/active.
*   Nenhuma decisão visual é deixada para a Fase 1.
#### Fallback
*   Se alguma nova classe CSS causar colisão, isolar os novos estilos sob o namespace `.ds-v24-*`.

---

### Fase 1: Atualização do Contrato Visual
#### Pré-condições
*   Fase 0 concluída com sucesso.
#### Ações
1.  **Item 1 (Seletor de Máquina):** Substituir o caminho de pasta na `.topbar__folder` de `01-PAINEL-CONTRATO-VISUAL.html` pelo componente dropdown `.machine-select` criado em C1.
2.  **Item 2 (Remover rótulo):** Remover `.zone-label` ("EDITOR DE LOTE") da tela de lote.
3.  **Item 3 (Abas flexíveis):** Implementar `.tabs-wrap` (C2) no grupo de abas Substituir/Inserir/Renomear/Remover.
4.  **Item 4 (Rail direito):** Ocultar textos no rail de abas do menu lateral direito, mantendo apenas ícones funcionais.
5.  **Item 5 (Modelos salvos):** Mover o seletor `.model-select` e o botão de salvar modelo para a área de compositor de edições conforme a decisão de design 4.
6.  **Item 6 (Botão importador):** Repadronizar o botão de importação da toolbar de trabalho para usar `.btn.ghost`.
7.  **Item 7 (Botão recolher menu composto):** Implementar o botão composto `.sbnav-toggle-composite` no menu lateral esquerdo conforme a decisão de design 5.
8.  **Item 8 (Botões de linha Editar/Excluir):** Substituir nas colunas de ação da tabela Explorer os stubs apenas de ícones pelos novos botões compostos (ícone + texto "Editar" / "Excluir") criados em C4.
9.  **Item 9 (Botão Executar):** Alterar a classe do botão Executar para `.btn.cta` garantindo a altura `--h-cta: 56px`.
10. **Item 10 (Grid sem vazio):** Aplicar o novo layout de grid de colunas para `.exphead`/`.exprow` no painel principal conforme C7.
11. **Item 11 (Relatar bug):** Adicionar o stub de botão `.tb-ic` de bug (C5) no header conforme a decisão de design 6.
12. **Item 12 (Gerenciar paleta):** Inserir botão de engrenagem no rodapé do `.toolrail`. Vincular script JS básico no HTML para alternar a classe `.managing` na `.snippanel`, alternando os stubs de ação de gerenciar nos itens conforme C6.
13. **Item 13 (Contagem de programas):** Remover a contagem da toolbar de trabalho e inseri-la no rodapé `.resumo-bar` à esquerda dos stats, mantendo o ID `wt-count` para atualização de estado dinâmico.
#### Critérios de Aceite
*   `01-PAINEL-CONTRATO-VISUAL.html` abre e funciona localmente em navegadores de forma fluida.
*   Nenhum erro de console JavaScript é gerado nas interações simuladas.
*   As 13 correções visuais e decisões de design fechadas refletem 100% o contrato do Design System.
#### Fallback
*   Em caso de regressão severa na UI, restaurar o backup de `01-PAINEL-CONTRATO-VISUAL.html` e reimplementar os itens incrementalmente.

---

### Fase 2: Elaboração do OpenSpec Backend (Fora de Implementação)
#### Pré-condições
*   Fase 1 concluída e validada visualmente.
#### Ações
1.  Escrever um documento de proposta detalhado para o OpenSpec de backend em `openspec/proposals/` ou `docs/operacional/` descrevendo:
    *   Modelo de isolamento e estrutura física de pastas por máquina em `data/maquinas/`.
    *   Sincronização do CRUD de snippets da paleta com o `library_store.py`.
    *   Lógica para chaveamento dinâmico de biblioteca, modelos e preferências ao alternar a máquina ativa no dropdown.
    *   Estratégia de migração dos arquivos legados globais (`library.json`, `settings.json`) para a estrutura isolada de máquina.
2.  Nenhum código Python de backend de persistência deve ser alterado nesta fase.
#### Critérios de Aceite
*   Proposta OpenSpec de backend redigida e salva no repositório.
#### Fallback
*   Caso o formato do OpenSpec precise de revisão, reagendar a aprovação do backend separadamente.

---

### Fase 3: QA e Validação Técnica
#### Pré-condições
*   Fase 1 e Fase 2 concluídas.
#### Ações
1.  **Testes Automatizados Python:** Executar a suite de testes existente no venv do app para assegurar que as mudanças de stubs no HTML não causaram regressões nas chamadas do motor do app real:
    ```powershell
    flownc\.venv\Scripts\python.exe -m pytest flownc/tests/
    ```
2.  **Análise Estática de Código:** Executar mypy e ruff para validar conformidade do código Python:
    ```powershell
    flownc\.venv\Scripts\python.exe -m mypy flownc/ --ignore-missing-imports
    flownc\.venv\Scripts\python.exe -m ruff check flownc/
    ```
3.  **Validação Visual Prática:** Iniciar a GUI do FlowNC real para confirmar se o QWebEngine renderiza o contrato atualizado sem distorções no shell do PySide.
4.  **Relatório de Auditoria:** Salvar um resumo de validação em `docs/operacional/RELATORIO-AUDITORIA-VISUAL.md`.
#### Critérios de Aceite
*   100% dos testes unitários em `flownc/tests/` continuam verdes.
*   Zero erros novos apontados pelo mypy ou ruff.
*   O aplicativo real inicializa normalmente e carrega o painel corrigido perfeitamente.
#### Fallback
*   Caso o venv apresente divergência de bindings, reverter classes CSS alteradas em `web_bridge.py` ou JS que afetem callbacks críticos da interface.
