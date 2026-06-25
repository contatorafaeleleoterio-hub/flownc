## ADDED Requirements

### Requirement: Suporte ao tipo Renomear na Configuração

O armazenamento e carregamento de configurações SHALL suportar edições do tipo **Renomear programa** (`rename`), serializando e deserializando o campo `novo_nome` de forma correta e omitindo os programas.

#### Scenario: Renomear programa sobrevive ao salvar/abrir
- **WHEN** o operador salva uma configuração que contém uma edição de renomear e depois a abre
- **THEN** a edição de renomear é reconstruída com o mesmo novo nome sugerido nos campos do compositor

### Requirement: Migração de Configurações Legadas (Leve)

Ao abrir um arquivo de configuração gravado no formato antigo (lista JSON direta na raiz ou arquivo sem o campo `schema_version`), o sistema SHALL ler com sucesso as edições e carregar a primeira troca (`swap`) de código encontrada nos campos do compositor sem gerar falhas na interface gráfica.

#### Scenario: Carregar lista direta legada
- **WHEN** o operador abre um arquivo JSON legado no formato `[ { "tipo": "swap", ... } ]`
- **THEN** o sistema lê com sucesso e preenche os campos do compositor com a primeira troca de código encontrada

## MODIFIED Requirements

### Requirement: Salvar configuração com nome (acesso rápido)

Ao clicar em **"Salvar configuração"**, o sistema SHALL obter a edição montada na aba ativa do compositor (seja ela Substituir, Inserir bloco ou Renomear programa) e salvá-la em arquivo, omitindo os programas.

#### Scenario: Salvar modelo da aba de Inserir bloco
- **WHEN** o operador preenche o bloco a inserir na aba Inserir bloco e clica em "Salvar configuração"
- **THEN** a configuração é salva com o tipo `ins` e os respectivos campos de inserção de bloco
