# Plano de Descoberta e Proposicao do Novo Painel

status: pronto para execucao da descoberta · criado em 2026-06-20

## Resumo
Este documento define o plano para construir uma **nova proposta de interacao do painel**, sem ainda criar o mockup final e sem implementar no app. O metodo base segue o guia industrial/HMI: **tarefa real -> arquitetura da informacao -> wireflow -> proposta do painel -> validacao**.

Neste ciclo, a ordem atual `configurar -> selecionar -> executar` **nao entra como regra fixa**. Ela sera tratada como hipotese de trabalho a ser redesenhada e validada contra a tarefa real do operador.

## Insumos confirmados
Usar como base obrigatoria:

- `docs/_canonico/guia-design-painel-industrial.md`
- `docs/_canonico/CONTEXTO-FLOWNC.md`
- `PLAN.md`
- `docs/_canonico/design-system.html`
- `docs/_canonico/DESIGN-SYSTEM.md`
- `docs/_canonico/MAPA-ELEMENTOS.md`


## Etapas do trabalho
1. **Consolidar o problema operacional**
   - Extrair dos docs o fluxo atual do operador, os estados do sistema, os pontos de erro ja conhecidos e as decisoes travadas.
   - Produzir uma matriz simples `tarefa x frequencia x criticidade x risco de erro`.
   - Marcar explicitamente o que ja e fato do projeto e o que ainda e hipotese.

2. **Mapear a arquitetura atual e suas tensoes**
   - Desenhar a arquitetura de uso atual do painel: telas, zonas, decisoes, dependencias e momentos de confirmacao.
   - Identificar onde o painel atual mistura coisas demais ao mesmo tempo: configurar, selecionar, revisar, executar, navegar, editar, verificar.
   - Registrar conflitos entre guia HMI/ISA-101, plano atual do projeto, proposta de redesign existente e contrato visual atual.

3. **Definir criterios de desenho da nova proposta**
   - Fixar um conjunto curto de criterios para avaliar qualquer alternativa de painel.
   - Criterios obrigatorios:
     - menor risco de erro operacional (prioridade absoluta);
     - leitura imediata do proximo passo;
     - estado do sistema visivel;
     - confirmacao proporcional ao risco;
     - preview/conferencia obrigatorio antes de executar;
     - compatibilidade com o design system aprovado;
     - flexibilidade estrutural (a navegacao e as telas do app se adaptam a melhor solucao de fluxo).
   - Incluir um criterio explicito para decidir se a ordem `configurar -> selecionar -> executar` permanece, muda ou vira variante hibrida.

4. **Gerar alternativas de arquitetura de interacao**
   - Criar de 2 a 3 abordagens de painel, em nivel de fluxo e zonas, nao em nivel visual final.
   - Cada alternativa deve descrever:
     - estado inicial;
     - sequencia principal;
     - como o operador seleciona escopo;
     - onde configura alteracoes;
     - onde revisa;
     - onde executa;
     - como recupera erro;
     - como navega para Editor, Codigos, Historico e Verificador.
   - Uma alternativa pode reaproveitar a logica atual; outra deve desafiar a ordem atual; uma terceira pode ser hibrida se fizer sentido.

5. **Escolher uma direcao principal**
   - Comparar as alternativas contra os criterios definidos.
   - Escolher 1 direcao principal e 1 reserva.
   - A direcao escolhida precisa vir com justificativa operacional, nao estetica.

6. **Transformar a direcao escolhida em blueprint de proposta**
   - Produzir o blueprint textual da nova proposta do painel:
     - objetivo do painel;
     - zonas fixas;
     - fluxo principal;
     - acoes primarias/secundarias;
     - estados vazios;
     - estados de erro;
     - estados de confirmacao;
     - comportamento de selecao;
     - comportamento de revisao/execucao;
     - relacao com as demais telas.
   - Esse blueprint sera a base do futuro mockup, mas ainda sem editar arquivo.

7. **Construir e Validar Wireframes de Baixa Fidelidade (Gate Conceitual)**
   - Desenhar esboços e diagramas de zonas estáticos (baixa fidelidade) demonstrando o fluxo de telas e a disposição de elementos sem polimento visual (CSS/HTML).
   - Validar a estrutura conceitual e o wireflow com o Mestre para obter a aprovação estrutural antes de gastar esforço de design.

8. **Fechar um plano de mockup de alta fidelidade (HTML/CSS)**
   - Converter os wireframes de baixa fidelidade aprovados em um plano operacional de mockup final:
     - quais partes desenhar primeiro no HTML/CSS;
     - quais telas precisam de interações reais;
     - quais decisões estéticas dependem dos tokens do design system.
   - O mockup interativo final em HTML/CSS só inicia após este gate.

## Entregaveis esperados
Ao fim desta fase de planejamento, o pacote deve conter:

- uma sintese do problema operacional do painel;
- uma matriz `tarefa x frequencia x criticidade x erro`;
- um diagnostico da arquitetura/interacao atual;
- de 2 a 3 alternativas de arquitetura de interação de baixa fidelidade;
- uma recomendacao principal com justificativa;
- um blueprint textual completo da nova proposta do painel;
- wireframes estáticos de baixa fidelidade demonstrando zonas e fluxos;
- um plano posterior de mockup interativo (HTML/CSS), ja quebrado em passos.

## Criterios de aceite
O plano estara pronto quando cumprir estes criterios:

- outro agente consegue usar o plano para criar a proposta sem inventar etapas;
- fica claro o que e decisao ja tomada, hipotese, conflito e lacuna;
- existe um metodo explicito para comparar alternativas, nao so opiniao visual;
- a nova proposta e guiada por tarefa e prevencao de erro, nao por estetica;
- os wireframes conceituais estáticos (baixa fidelidade) são estabelecidos como gate obrigatório antes do mockup de alta fidelidade;
- o plano separa claramente descoberta, proposta de baixa fidelidade, mockup e implementacao no app;
- nenhum passo exige editar o app ou o mockup interativo ainda.

## Assuncoes
- Esta etapa **nao cria o novo painel**, apenas o plano para chegar a nova proposta.
- O contrato visual e o design system continuam validos como restricao visual de estilo (cores, tipografia, bordas), mesmo que a arquitetura de interacao seja completamente redefinida.
- **Estrutura de Navegação:** A Edição em Lote será a tela principal padrão do sistema (onde o usuário cai por padrão); utilitários, referências e ferramentas secundárias orbitam no menu lateral.
- **Autonomia de Fluxo:** A lógica e ordem de processamento do core (motor de verificação, fluxo de gravação) podem ser alteradas se isso trouxer ganhos de segurança.
- **Rigor de Segurança:** A gravação/publicação real terá como gate obrigatório um fluxo de conferência/preview das edições.
- **Navegação Estanque de Bibliotecas:** A tela de Edição em Lote foca estritamente em sua tarefa e consome os dados; a edição e gerenciamento do catálogo e das referências ocorrem em telas separadas dedicadas.
- **Integração de Detalhes:** O Editor de código individual (edição manual pontual) e o Histórico de alterações serão integrados de forma inline/Split Screen na tela do Lote para manter o contexto visual do operador.
- **Varredura Dedicada:** A Verificação/Auditoria de Lote (auditoria pura de segurança dos arquivos) será mantida em uma tela independente e separada da Edição em Lote.
- Se faltar informacao sobre frequencia real, criticidade e erro do operador, isso entra como lacuna explicita no plano e nao sera preenchido no chute.
