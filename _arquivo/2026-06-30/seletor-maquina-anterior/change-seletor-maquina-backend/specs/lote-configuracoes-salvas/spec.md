## MODIFIED Requirements

### Requirement: Configuracoes salvas isoladas por maquina

O armazenamento de configuracoes/modelos salvos SHALL usar o diretorio `presets/` da maquina ativa. Ao alternar a maquina ativa, a lista de configuracoes disponiveis SHALL ser recarregada somente a partir do perfil selecionado.

#### Scenario: Salvar configuracao na maquina ativa

- **WHEN** o operador salva uma configuracao chamada "G54 para G55" com "Torno Nardini" ativo
- **THEN** o arquivo e gravado em `data/maquinas/torno-nardini/presets/`

#### Scenario: Configuracao nao aparece em outra maquina

- **WHEN** o operador alterna para "Centro Romi D800"
- **THEN** a configuracao "G54 para G55" nao aparece, salvo se tambem existir no `presets/` dessa maquina

### Requirement: Abrir configuracao respeita contexto de maquina

Clicar em abrir configuracao SHALL listar apenas configuracoes da maquina ativa e carregar as edicoes no lote usando a biblioteca e preferencias desse mesmo contexto.

#### Scenario: Abrir lista modelos da maquina ativa

- **WHEN** "Centro Romi D800" esta ativo e o operador abre o seletor de modelos
- **THEN** o sistema lista somente os modelos salvos em `data/maquinas/centro-romi-d800/presets/`

### Requirement: Migracao de configuracoes legadas para maquina padrao

Ao habilitar perfis de maquina pela primeira vez, o sistema SHALL copiar configuracoes legadas globais para a pasta `presets/` da maquina padrao sem apagar os arquivos originais.

#### Scenario: Presets legados copiados

- **WHEN** existem arquivos em `data/presets/` antes da migracao
- **THEN** esses arquivos ficam disponiveis em `data/maquinas/torno-nardini/presets/` apos a migracao
