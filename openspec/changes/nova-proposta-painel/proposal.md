## Why

O FlowNC ja tem um app funcional e um plano canonico para a proxima fronteira, mas a arquitetura do novo painel ainda precisa ser descoberta e validada antes de virar mockup ou codigo. Esta change formaliza essa fase para reduzir retrabalho, evitar herdar uma ordem de interacao fraca e garantir que o desenho nasca da tarefa real do operador.

O foco desta etapa e conceitual: sintetizar o problema, explicitar lacunas, comparar alternativas e fechar um blueprint textual que possa virar wireframe de baixa fidelidade sem improviso.

## What Changes

- Executar a fase de descoberta e proposicao do novo painel como uma change rastreavel do OpenSpec.
- Consolidar o problema operacional atual, as tensoes de arquitetura e os criterios de avaliacao da nova proposta.
- Produzir 2 a 3 alternativas de arquitetura de interacao em nivel de fluxo e zonas, nao de estilo final.
- Escolher uma direcao principal e uma reserva com justificativa operacional.
- Entregar o blueprint textual da nova proposta do painel.
- Criar wireframes estaticos de baixa fidelidade como gate conceitual antes de qualquer mockup de alta fidelidade.
- Fechar o plano operacional do mockup HTML/CSS que vira a base da fase seguinte.
- **BREAKING**: esta change nao altera o app nem o mockup final existente; ela redefine a base conceitual que as proximas changes vao implementar.

## Capabilities

### New Capabilities
- `nova-proposta-painel`: descoberta e proposicao da nova arquitetura de interacao do painel, incluindo sintese do problema, diagnostico da arquitetura atual, criterios, alternativas, blueprint, wireframes e plano de mockup.

### Modified Capabilities

*(Nenhuma. Esta change nao muda requisitos de comportamento do app; prepara o terreno para as changes futuras.)*

## Impact

- `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md` passa a ser o guia operacional da change.
- `docs/_canonico/CONTEXTO-FLOWNC.md`, `PLAN.md`, `HANDOFF.md` e docs relacionados podem receber sincronizacoes de estado e decisoes consolidadas.
- `mockups/` continua fora da implementacao final; os wireframes desta change servem de gate conceitual para a proxima fase.
- Nenhum modulo de producao em `flownc/` deve ser alterado nesta change.
