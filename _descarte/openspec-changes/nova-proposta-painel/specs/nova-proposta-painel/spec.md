## ADDED Requirements

### Requirement: Nova proposta de painel produz pacote de descoberta completo
O sistema SHALL produzir um pacote de descoberta para a nova proposta de painel contendo, no minimo: sintese do problema operacional, diagnostico da arquitetura atual, criterios de avaliacao, 2 a 3 alternativas de interacao, direcao principal e reserva, blueprint textual, wireframes estaticos de baixa fidelidade e plano do mockup de alta fidelidade.

#### Scenario: Pacote completo gerado
- **WHEN** a change `nova-proposta-painel` e executada ate sua conclusao
- **THEN** todos os entregaveis listados no requisito estao presentes e coerentes entre si

### Requirement: A proposta deve comparar alternativas por criterio operacional
O sistema SHALL definir criterios de avaliacao que priorizem risco de erro operacional, clareza do proximo passo, visibilidade de estado, confirmacao proporcional ao risco, preview antes de executar, compatibilidade com o design system e flexibilidade estrutural.

#### Scenario: Alternativas sao avaliadas de forma rastreavel
- **WHEN** o pacote de descoberta apresenta mais de uma alternativa de interacao
- **THEN** cada alternativa e comparada contra os criterios definidos
- **AND** a direcao escolhida inclui justificativa operacional, nao estetica

### Requirement: Lacunas e conflitos devem permanecer explicitos
O sistema SHALL registrar lacunas, conflitos entre fontes e hipoteses como tal, sem preenchimento por chute ou suposicao silenciosa.

#### Scenario: Informacao operacional incompleta
- **WHEN** algum dado de frequencia, criticidade ou risco nao estiver confirmado
- **THEN** o pacote marca o dado como lacuna explicita
- **AND** nao inventa valor para fechar o vazio

### Requirement: A change nao pode avancar para implementacao sem gates
O sistema SHALL manter a separacao entre descoberta, mockup e implementacao no app. Esta change SHALL not alterar o codigo de producao em `flownc/` nem iniciar o mockup final de alta fidelidade.

#### Scenario: Change ainda em descoberta
- **WHEN** a change esta produzindo o pacote de descoberta
- **THEN** nenhum arquivo de producao em `flownc/` e modificado
- **AND** o mockup final nao e iniciado nesta change

### Requirement: Decisoes duradouras sao consolidadas nos docs canonicos
O sistema SHALL consolidar as decisoes duradouras e aprendizados relevantes em `docs/_canonico/CONTEXTO-FLOWNC.md` e no `HANDOFF.md` ao final do ciclo.

#### Scenario: Sessao encerrada
- **WHEN** a change e finalizada
- **THEN** as decisoes duradouras estao refletidas nos docs canonicos apropriados
- **AND** o estado de continuidade da proxima sessao e registrado no `HANDOFF.md`
