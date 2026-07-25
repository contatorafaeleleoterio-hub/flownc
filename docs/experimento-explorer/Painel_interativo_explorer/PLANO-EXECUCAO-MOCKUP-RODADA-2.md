# PLANO DE EXECUÇÃO SIMPLES — Protótipo do Painel (Rodada 2)

> ⛔ **EXECUTADO E SUPERADO (25/07/2026).** Todas as sessões concluídas. Registro histórico — não usar como plano. O único plano vivo da frente Explorer é `05-PLANO-DE-EXECUCAO-MVP.md` (nesta pasta).

**Alvo:** [01-MOCKUP-EXPLORER.html](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/experimento-explorer/01-MOCKUP-EXPLORER.html) (Mockup da Frente Explorador + Área de Trabalho)  
**Base de Regras:** [03-DECISOES-PAINEL.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/experimento-explorer/03-DECISOES-PAINEL.md) §10 (Os 9 Itens Decididos com o Mestre)  
**Metodologia:** Divisão em 4 Sessões de Execução (via `PROTOCOLO-DE-AUDITORIA-E-CHUNKING.md`) para garantir **margem de 30% de folga de tokens** e **zero regressão visual/funcional**.

---

## Como Funciona o Plano Simples
Em vez de tentar alterar os 9 itens em um único turno longo e sobrecarregar o arquivo monólito de 328 KB, executaremos o plano em **4 sessões isoladas e leves**. 
A cada sessão:
1. Abrimos apenas o trecho do HTML que precisa mudar (via `grep_search` / edição direcionada).
2. Aplicamos os itens da sessão.
3. Você abre o `01-MOCKUP-EXPLORER.html` no navegador para testar/conferir.
4. Fechamos a sessão com Check-in e partimos para a próxima com contexto limpo!

---

## Índice de Sessões & Acompanhamento

### ✅ Sessão 1 (CONCLUÍDA): A Alma CNC & Motor de Destino Declarado (WCS)
> **Objetivo:** Transformar a tabela comum em uma tabela CNC e implementar a regra "grupo = destino WCS".  
> **Itens do Roteiro:** `A1/A4` + `B1` (Itens 1 e 2 do §10)

- [x] **1.1. Injeção de Badges na Coluna "Códigos" (`B1`):** Substituir a coluna "Tipo" pela coluna "Códigos" no Explorador, detectando e renderizando chips visuais para ponto zero (`G54`), ferramentas (`T01`, `T05`), rotação (`S2500`) e alerta para dois WCS distintos (`⚠`).
- [x] **1.2. Semântica "Destino Declarado" (`A1/A4`):** Atualizar o motor dos grupos na Área de Trabalho para que pertencer ao grupo `G55` signifique *"este programa rodará em G55"*.
- [x] **1.3. Relatório e Alertas da Conferência (`A1/A4`):** Fazer a simulação do "Conferir" gerar o relatório automático: *"O2500: encontrado G54 (2×) → será G55"*, alertando conflitos se houver `G92` ou `G10 L2`.
- [x] **1.4. Ajuste do Setup:** Remover o chip explícito e redundante `G54→G55` de dentro do bloco de Ponto Zero do Setup (pois o grupo já dita o destino).

---

### ✅ Sessão 2 (CONCLUÍDA): Ergonomia do Carrinho & Resumo Vivo no Setup
> **Objetivo:** Tornar clara a seleção multi-pasta e dar transparência às intenções configuradas antes do envio.  
> **Itens do Roteiro:** `A2/A10` + `A3` + `A8/A9` (Itens 3, 4 e 5 do §10)

- [x] **2.1. Chegada Pré-Marcada (`A2/A10`):** Ao clicar em "Enviar para Área de Trabalho", fazer os programas chegarem **marcados** na lista da Área, com pulso laranja e a gaveta de Configuração já aberta no formato **Setup**.
- [x] **2.2. Carrinho Multi-Pasta (`A3`):** Transformar o contador de seleção em um botão interativo (`"N selecionados ▾"`) com popover que lista nome do programa, pasta de origem e botão `✕` para exclusão individual sem perder a navegação.
- [x] **2.3. Resumo Vivo e Alcance (`A8/A9`):** Criar a linha de resumo em tempo real acima do botão do Setup (*"Vai criar 3 edições em 2 programas..."*) e alterar o rótulo do botão de replicação para exibir o alcance: *"Replicar no grupo (14)"*.

---

### ✅ Sessão 3 (CONCLUÍDA): Lote na Área de Trabalho & Utilitários de Chão de Fábrica
> **Objetivo:** Dar poder de gestão rápida por grupo na Área de Trabalho e disponibilizar a calculadora no preenchimento de parâmetros.  
> **Itens do Roteiro:** `B4/B5` + `A5/A7` (Itens 6 e 7 do §10)

- [x] **3.1. Cabeçalho de Grupo Agregado (`B4`):** Adicionar no topo sticky de cada grupo na Área de Trabalho os contadores (*"2 programas · 5 edições · 1 aviso"*) e o clique para marcar/desmarcar todos os programas do grupo.
- [x] **3.2. Executar por Grupo (`B5`):** Adicionar no modal de confirmação do botão "Executar" caixas de seleção (`[x] G54`, `[x] G55`) para permitir rodar apenas uma fixação por vez.
- [x] **3.3. Utilitários no Trilho e Calculadora no RPM (`A5/A7`):** Unificar os ícones do trilho entre Editor e Área de Trabalho, embutir o ícone da Calculadora dentro do campo de RPM do Setup com o botão de retorno *"Usar no campo"*. Adicionar a frase permanente *"Salvar grava direto no arquivo"* no Editor Rápido com toast de *"Desfazer"* de 5s.

---

### ✅ Sessão 4 (CONCLUÍDA): Acabamento, Favoritos & Responsividade 1366×768
> **Objetivo:** Fechar o ciclo visual, melhorar a descoberta por não-técnicos e garantir compactação em monitores de 17".  
> **Itens do Roteiro:** `B2/B6/B8` + `A6 + B7` (Itens 8 e 9 do §10)

- [x] **4.1. Rótulos e Nomes Claros (`B2/B6`):** Adicionar rótulos curtos sob cada ícone do trilho lateral (`Editor`, `Calc.`, `Tabelas`, `Configurar`) e oficializar o nome das abas do painel como **"Setup | Por código"**.
- [x] **4.2. Favoritos e Recentes (`B8`):** Adicionar o botão de estrela (`⭐`) na barra de caminho para favoritar pastas e dividir os recentes na tela inicial em **"Pastas recentes"** e **"Programas recentes"**.
- [x] **4.3. Relatório de Execução com 2 Saídas (`A6`):** No fim da execução bem-sucedida, exibir duas opções explícitas de saída: *"Limpar concluídos da área"* ou *"Voltar ao Explorador"*.
- [x] **4.4. Compactação em Telas ≤1366px (`B7`):** Implementar regra para que, ao abrir qualquer gaveta lateral em resoluções ≤1366×768 (monitor padrão de 17" de fábrica), as colunas *Modificado* e *Tamanho* sejam ocultadas automaticamente para liberar espaço para o G-code.

---

## Como Iniciar Agora
Para começarmos a codificar a **Sessão 1 (A Alma CNC & Motor de Destino Declarado)** diretamente no arquivo `01-MOCKUP-EXPLORER.html`, basta você responder:

> **"pode seguir com a Sessão 1"**
