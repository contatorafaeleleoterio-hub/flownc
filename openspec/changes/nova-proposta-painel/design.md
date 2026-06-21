## Context

Esta change nao implementa o app nem o mockup final. Ela formaliza a fase de descoberta e proposicao do novo painel do FlowNC, usando como base o plano canonico `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md`, o contexto unico `docs/_canonico/CONTEXTO-FLOWNC.md` e o guia metodologico `docs/_canonico/guia-design-painel-industrial.md`.

O problema tecnico nao e de codigo de producao ainda; e de definicao de arquitetura de interacao. O painel precisa ser redesenhado a partir da tarefa real do operador, com comparacao explicita entre alternativas, sem herdar uma ordem de fluxo fraca por inercia.

## Goals / Non-Goals

**Goals:**
- Produzir uma base de decisao rastreavel para o novo painel.
- Manter as lacunas, conflitos e hipoteses visiveis em vez de inferidas.
- Separar descoberta, proposta de baixa fidelidade, mockup e implementacao.
- Garantir que o resultado possa alimentar a proxima change sem retrabalho estrutural.

**Non-Goals:**
- Nao alterar `flownc/` nesta change.
- Nao implementar o mockup HTML/CSS final.
- Nao decidir o desenho visual final do painel.
- Nao revisar funcionalidades de negocio fora do escopo da proposta de painel.

## Decisions

1. **A change tera uma unica capacidade nova, centrada na descoberta do painel.**
   - Alternativa considerada: dividir em varias capacidades pequenas por etapa.
   - Rationale: a descoberta depende de um encadeamento forte entre problema, criterios, alternativas e blueprint; quebrar isso em capacidades separadas enfraqueceria a rastreabilidade.

2. **O conteudo canonico desta change fica concentrado em um pacote de artefatos curto: proposta, design, spec e tarefas.**
   - Alternativa considerada: adiar a formalizacao para depois do wireframe.
   - Rationale: a fase precisa ser explicitada agora para servir de contrato para as proximas changes, especialmente porque o plano manda separar descoberta de mockup.

3. **A change trata o plano como fonte de verdade operacional, nao como doc decorativo.**
   - Alternativa considerada: copiar o plano sem amarrar os entregaveis.
   - Rationale: sem os entregaveis mandatarios, a change poderia ser considerada concluida sem realmente produzir a base de decisao.

4. **Gaps sao mantidos como gaps.**
   - Alternativa considerada: completar lacunas com suposicoes plausiveis.
   - Rationale: no dominio do FlowNC, inventar informacao sobre fluxo, criticidade ou risco de erro pode distorcer a proposta e contaminar o desenho futuro.

5. **A saida desta change deve ser suficientemente clara para virar entrada da proxima fase.**
   - Alternativa considerada: produzir apenas um resumo narrativo.
   - Rationale: a proxima etapa precisa de blueprint, wireframes e plano de mockup, nao de texto solto.

## Risks / Trade-offs

- [Risco] Ambiguidades entre docs antigos e docs canonicos podem puxar a proposta para direcoes conflitantes.
  [Mitigacao] Priorizar os docs canonicos e registrar qualquer divergencia como decisao ou lacuna explicita.

- [Risco] A change ficar abstrata demais e nao gerar material acionavel.
  [Mitigacao] Exigir entregaveis concretos: diagnostico, alternativas, direcao escolhida, blueprint, wireframes e plano de mockup.

- [Risco] Escopo crescer e invadir implementacao do app.
  [Mitigacao] Manter a fronteira da change fora de `flownc/` e fora do mockup final.

- [Risco] Decisoes importantes ficarem espalhadas em varios documentos.
  [Mitigacao] Consolidar as decisoes duradouras nos docs canonicos ao fechar a sessao.

## Migration Plan

1. Executar esta change para produzir a base conceitual do novo painel.
2. Consolidar o resultado nos docs canonicos e no handoff.
3. Usar o blueprint e os wireframes aprovados como entrada da proxima change de mockup.
4. So depois da aprovacao do mockup abrir a fase de implementacao no app.

## Open Questions

- Qual nome final deve ser usado para a proposta do painel na documentacao consolidada?
- A tela de Verificacao entra como painel independente desde o inicio ou como parte de um fluxo guiado na primeira iteracao da proposta?
- Quais lacunas do contexto operacional exigem validacao manual antes de virar wireframe?
