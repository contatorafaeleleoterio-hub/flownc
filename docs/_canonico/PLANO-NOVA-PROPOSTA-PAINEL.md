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
- `docs/PROPOSTA-REDESIGN-LOTE.md`
- `docs/GUIA-INTERACOES.md`
- `mockups/painel_final_aprovado.html`
- `docs/_canonico/design-system.html`
- `docs/_canonico/DESIGN-SYSTEM.md`
- `docs/_canonico/MAPA-ELEMENTOS.md`
- `docs/CONTEXTO-IA.md`
- `HANDOFF.md`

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
     - menor risco de erro operacional;
     - leitura imediata do proximo passo;
     - estado do sistema visivel;
     - confirmacao proporcional ao risco;
     - preview antes de executar;
     - compatibilidade com o design system aprovado;
     - viabilidade dentro do shell do app/mockup atual.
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

7. **Fechar um plano de mockup**
   - Converter o blueprint em um plano operacional de mockup:
     - quais partes desenhar primeiro;
     - quais telas precisam alta fidelidade;
     - quais podem nascer como esqueleto;
     - quais decisoes precisam de gate do Mestre antes de seguir.
   - O mockup futuro deve nascer so depois desta etapa.

## Entregaveis esperados
Ao fim desta fase de planejamento, o pacote deve conter:

- uma sintese do problema operacional do painel;
- uma matriz `tarefa x frequencia x criticidade x erro`;
- um diagnostico da arquitetura/interacao atual;
- de 2 a 3 alternativas de arquitetura de interacao;
- uma recomendacao principal com justificativa;
- um blueprint textual completo da nova proposta do painel;
- um plano posterior de mockup, ja quebrado em passos.

## Criterios de aceite
O plano estara pronto quando cumprir estes criterios:

- outro agente consegue usar o plano para criar a proposta sem inventar etapas;
- fica claro o que e decisao ja tomada, hipotese, conflito e lacuna;
- existe um metodo explicito para comparar alternativas, nao so opiniao visual;
- a nova proposta e guiada por tarefa e prevencao de erro, nao por estetica;
- o plano separa claramente descoberta, proposta, mockup e implementacao no app;
- nenhum passo exige editar o app ou o mockup ainda.

## Assuncoes
- Esta etapa **nao cria o novo painel**, apenas o plano para chegar a nova proposta.
- O contrato visual e o design system continuam validos como restricao visual, mesmo que a arquitetura de interacao seja redesenhada.
- A ordem atual `configurar -> selecionar -> executar` sera **reavaliada**, nao presumida.
- Se faltar informacao sobre frequencia real, criticidade e erro do operador, isso entra como lacuna explicita no plano e nao sera preenchido no chute.
