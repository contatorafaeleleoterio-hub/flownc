# Nova Proposta de Painel

## 1. Diagnostico e contexto

### 1.1 Sintese do problema operacional
O FlowNC ja executa tarefas reais, mas a arquitetura de interacao do painel ainda nao esta fechada. O problema desta change nao e de codigo nem de estilo; e de ordem operacional. Precisamos redesenhar o painel a partir da tarefa real do operador para reduzir erro, deixar o proximo passo evidente e manter a conferencia/publish sob controle de risco.

O ponto central e simples: hoje ha uma tendencia a misturar selecao, configuracao, revisao, edicao, verificacao e execucao em superficies demais ou em pontos pouco claros. A nova proposta precisa separar melhor:

- o que e navegar;
- o que e preparar;
- o que e revisar;
- o que e executar;
- o que e apenas consultar.

### 1.2 Lacunas mantidas como lacunas
Esta change nao inventa dados que o contexto ainda nao confirmou. Permanecem explicitamente em aberto:

- frequencia real de uso por tarefa;
- criticidade relativa entre editar, conferir e publicar em campo;
- quanto da edicao deve ficar inline e quanto deve ficar em superficie dedicada;
- qual combinacao exata de telas e zonas gera menor risco de erro no uso real;
- qual formato de verificacao oferece mais clareza sem travar o fluxo.

Essas lacunas sao parte da descoberta, nao falhas do documento.

## 2. Arquitetura atual e tensoes

### 2.1 Mapa operacional atual
O estado atual do produto, visto pela experiencia do usuario, e este:

- `Lote` concentra o fluxo principal de arquivo em massa e a decisao de avancar.
- `Editor` resolve a edicao pontual e detalhada.
- `Códigos` guarda a base operacional de codigos e blocos.
- `Histórico` preserva rastreabilidade de alteracoes.
- `Verificação` passa a existir como necessidade de produto e precisa de um lugar claro no fluxo.

### 2.2 Tensoes principais
As tensoes que mais importam para a nova proposta sao:

1. O painel ainda pode misturar tarefas de natureza diferente na mesma superficie.
2. A ordem `configurar -> selecionar -> executar` nao pode continuar sendo tratada como verdade fixa sem avaliacao.
3. A conferencia precisa aparecer como gate proporcional ao risco, nao como detalhe secundario.
4. O usuario precisa enxergar imediatamente onde esta, o que foi preparado e o que ainda falta antes de publicar.
5. O contrato visual e o design system estao dados, mas a arquitetura de interacao ainda precisa ser decidida por tarefa, nao por estetica.

### 2.3 Conflitos entre fluxo, tarefas e contrato visual

- O fluxo operacional real pede menos alternancia mental entre superficies.
- As tarefas de edicao e consulta pedem proximidade com o momento de uso.
- A publicacao real pede confirmacao mais forte do que uma acao comum.
- O design system manda no visual, mas nao define sozinho a melhor ordem de uso.

## 3. Criterios de avaliacao

Os criterios abaixo serao usados para julgar qualquer alternativa:

| Prioridade | Criterio | O que significa na pratica |
|---|---|---|
| 1 | Menor risco de erro operacional | A proposta nao pode esconder consequencias nem facilitar execucao apressada |
| 2 | Clareza do proximo passo | O usuario deve saber o que fazer sem leitura extra |
| 3 | Visibilidade de estado | O painel precisa mostrar o que foi selecionado, preparado, conferido e pendente |
| 4 | Confirmacao proporcional ao risco | Acoes mais sensiveis exigem mais sinal e mais friccao |
| 5 | Preview antes de executar | Publicar nunca deve aparecer sem uma leitura previa do impacto |
| 6 | Compatibilidade com o design system | A nova estrutura precisa caber nos tokens, tipografia e padroes aprovados |
| 7 | Flexibilidade estrutural | Se a melhor ordem mudar, a navegacao precisa acomodar sem quebrar o app |

Critério auxiliar: verificar se a proposta suporta tanto o operador rapido quanto o operador que precisa de mais leitura e conferencias.

## 4. Alternativas

### Alternativa A - Centro operacional com detalhe lateral
O Lote continua sendo o centro da experiencia. O painel principal guarda o trabalho de maior volume e um painel lateral mostra detalhes, historico e editacao pontual quando necessario.

Pontos fortes:

- preserva bastante do mental model atual;
- reduz troca de telas;
- favorece operacao rapida.

Pontos fracos:

- pode continuar concentrando carga demais no centro;
- o gate de conferencia pode ficar menos evidente se nao for muito bem desenhado;
- depende bastante de disciplina visual para nao virar um painel sobrecarregado.

### Alternativa B - Fluxo guiado por etapas
O painel assume um encadeamento mais explicito: selecionar escopo, preparar alteracoes, revisar, verificar e publicar. Cada etapa tem seu estado e seu proposito.

Pontos fortes:

- reduz ambiguidade;
- torna o gate de conferencia mais visivel;
- ajuda usuario novo a entender a sequencia.

Pontos fracos:

- pode parecer mais lento para uso experiente;
- aumenta a sensacao de "modo";
- pode dividir demais a tarefa se a operacao for muito recorrente.

### Alternativa C - Cockpit hibrido com gate de verificacao
O painel principal vira um cockpit de operacao: a superficie central permanece focada na tarefa do lote, enquanto uma faixa de detalhe contextual ajuda a preparar, revisar e entender impactos. A verificacao vira gate dedicado antes da publicacao.

Pontos fortes:

- combina rapidez com controle de risco;
- deixa a tarefa principal no centro sem sacrificar detalhes;
- permite fluxo forte para usuario experiente e leitura suficiente para iniciante.

Pontos fracos:

- exige disciplina de arquitetura para nao virar uma colagem de superficies;
- depende de um bom desenho de estados vazios, prontos e bloqueados.

## 5. Comparacao e direcao

| Criterio | A | B | C |
|---|---|---|---|
| Risco operacional | medio | baixo | baixo |
| Clareza do proximo passo | medio | alto | alto |
| Visibilidade de estado | medio | alto | alto |
| Confirmacao proporcional | medio | alto | alto |
| Preview antes de executar | medio | alto | alto |
| Compatibilidade com o DS | alto | alto | alto |
| Flexibilidade estrutural | medio | medio | alto |

### Direcao principal
**Cockpit hibrido com gate de verificacao (Alternativa C).**

Motivo operacional: ela preserva o centro de gravidade do trabalho sem esconder o risco real da publicacao. E a melhor combinacao entre agilidade de uso e controle de erro para o contexto do FlowNC.

### Direcao reserva
**Fluxo guiado por etapas (Alternativa B).**

Motivo operacional: e a reserva mais segura caso os wireframes mostrem que o publico precisa de mais orientacao explicita antes de ganhar velocidade.

## 6. Blueprint textual

### 6.1 Objetivo do painel
Dar ao operador um lugar unico para entender o lote, preparar alteracoes, rever o impacto e publicar com conferencia clara.

### 6.2 Zonas fixas

1. Top bar
   - identidade;
   - contexto atual;
   - estado da operacao;
   - acesso a comandos globais.

2. Rail lateral
   - grupos de navegacao;
   - areas de operacao principal;
   - areas auxiliares de consulta e rastreio.

3. Superficie central
   - lote em foco;
   - lista do que sera afetado;
   - resumo do que falta para concluir.

4. Faixa contextual/detalhe
   - editor pontual;
   - historico;
   - informacao de apoio;
   - verificacao quando for necessario manter o contexto visual perto da tarefa.

5. Faixa de confirmacao
   - preview;
   - resumo do impacto;
   - confirmacao proporcional ao risco;
   - publicacao final.

### 6.3 Fluxo principal

1. O usuario entra no lote ou no contexto principal.
2. Seleciona o escopo do que sera afetado.
3. Prepara as alteracoes no contexto certo.
4. Revisa o impacto antes de confirmar.
5. Passa pela verificacao quando o risco exigir.
6. Publica somente depois do preview e da confirmacao.
7. O historico registra o que foi feito.

### 6.4 Acoes primarias e secundarias

**Primarias**

- conferir;
- revisar;
- publicar;
- abrir verificacao;
- salvar alteracao.

**Secundarias**

- consultar codigos;
- abrir historico;
- navegar para editor;
- acessar blocos reutilizaveis;
- cancelar ou voltar.

### 6.5 Estados que precisam aparecer

- vazio;
- parcialmente pronto;
- pronto para revisar;
- pronto para verificar;
- bloqueado por inconsistencia;
- em confirmacao;
- publicado.

### 6.6 Regras de comportamento

- Nenhuma publicacao real entra sem preview.
- A verificacao nao deve parecer opcional quando houver risco alto.
- O usuario deve conseguir reconhecer o estado do painel sem depender de mensagem longa.
- A navegaçao nao deve disputar espaco com a tarefa principal.
- A estrutura deve funcionar tanto com poucos itens quanto com muitos itens.

## 7. Wireframes estaticos de baixa fidelidade

### 7.1 Home do painel

```text
+----------------------------------------------------------------------------------+
| Top bar: logo | contexto atual | estado | atalho global | status de seguranca   |
+----------------------+-----------------------------------------------------------+
| Rail por grupos      | Superficie central do lote                                 |
| - Operacao           | +-------------------------------------------------------+ |
| - Edicao             | | Resumo do escopo selecionado                          | |
| - Consulta           | |-------------------------------------------------------| |
| - Historico          | | Lista do que sera afetado                             | |
| - Verificacao        | |                                                       | |
|                      | | Preview / impacto / pendencias                        | |
|                      | |                                                       | |
|                      | | [Conferir]   [Verificar]   [Publicar]                 | |
|                      | +-------------------------------------------------------+ |
+----------------------+-----------------------------------------------------------+
```

### 7.2 Superficie de edicao/detalhe

```text
+----------------------------------------------------------------------------------+
| Top bar                                                                          |
+----------------------+------------------------------+----------------------------+
| Rail                 | Editor / detalhe contextual   | Resumo de impacto          |
|                      |------------------------------|----------------------------|
|                      | Busca / substituicao         | O que muda                 |
|                      | area de aviso fixa           | O que falta validar        |
|                      | area de texto / bloco        | Historico local            |
|                      | barra de salvar dedicada     | [Desfazer] [Refazer]       |
+----------------------+------------------------------+----------------------------+
```

### 7.3 Gate de verificacao

```text
+----------------------------------------------------------------------------------+
| Top bar                                                                          |
+----------------------+-----------------------------------------------------------+
| Rail                 | Verificacao em lote                                       |
|                      |-----------------------------------------------------------|
|                      | Escopo: programas marcados                                |
|                      | Criterios / codigos a checar                              |
|                      | Relatorio codigo x programa                               |
|                      | Ausente / presente / quantidade                           |
|                      |                                                           |
|                      | [Revisar]   [Voltar]   [Publicar]                         |
+----------------------+-----------------------------------------------------------+
```

### 7.4 Fluxo resumido

```mermaid
flowchart LR
  A["Entrada no lote"] --> B["Selecionar escopo"]
  B --> C["Preparar alteracoes"]
  C --> D["Preview do impacto"]
  D --> E["Verificacao"]
  E --> F["Confirmacao"]
  F --> G["Publicacao"]
  G --> H["Historico"]
```

## 8. Plano operacional do mockup HTML/CSS

O mockup de alta fidelidade viria depois desta change, e apenas depois da aprovacao dos wireframes. A ordem de construcao recomendada e:

1. montar a estrutura base do shell;
2. desenhar rail, top bar e superficie central;
3. fechar a faixa contextual/detalhe;
4. desenhar a camada de confirmacao e preview;
5. aplicar tokens, estados e contrastes do design system;
6. adicionar interacoes reais de navegaçao e troca de estado;
7. validar o fluxo principal com foco em seguranca e leitura;
8. somente entao abrir a change de implementacao no app.

### O que precisa de interacao real no mockup

- navegação entre zonas;
- abertura e fechamento da faixa contextual;
- entrada e saida do gate de verificacao;
- confirmacao antes de publicar;
- estados vazio, pronto, bloqueado e publicado.

### O que fica proibido nesta change

- editar `flownc/`;
- transformar o mockup final em implementacao;
- definir estilo final sem wireframe aprovado;
- preencher lacuna com suposicao silenciosa.

## 9. Saida esperada desta fase

Esta change fecha quando existir:

- sintese clara do problema;
- mapa da arquitetura atual e suas tensoes;
- criterios de avaliacao;
- alternativas comparadas;
- direcao principal e reserva;
- blueprint textual;
- wireframes de baixa fidelidade;
- plano operacional do mockup de alta fidelidade.

O resultado deve servir diretamente como entrada da proxima fase, sem retrabalho de estrutura.
