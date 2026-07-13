# Contrato de Licença de Usuário Final (EULA) e Termos de Uso Simplificados

> **Documento:** `06-TERMOS-E-EULA-SIMPLIFICADO.md`  
> **Status:** Proposta Jurídica Aprovada  
> **Objetivo:** Estabelecer a proteção jurídica cível do FlowNC contra litígios decorrentes de acidentes e colisões de máquinas CNC no chão de fábrica, definindo regras claras de reembolso e privacidade (LGPD).

---

## 1. LIMITAÇÃO EXPLICITA DE RESPONSABILIDADE MECÂNICA (Cláusula de Sinistro)

> [!WARNING]
> **LEIA COM ATENÇÃO ANTES DE UTILIZAR O SOFTWARE EM MÁQUINAS REAIS.**

1.  **Ferramenta de Apoio Teórico:** O FlowNC é um software de auxílio à conferência textual, linter e edição em lote de códigos CNC (G-code). Embora o motor verifique parâmetros baseados em dialetos de comandos industriais (Fanuc, Siemens, Haas), **o software não substitui a validação humana e a simulação de trajetórias tridimensionais (CAM/Backplot) da máquina**.
2.  **Isenção Total de Danos Materiais:** O desenvolvedor/proprietário do FlowNC **NUNCA** será responsável perante o licenciado (operador, programador ou ferramentaria) por quaisquer danos diretos, indiretos, incidentais ou consequenciais sofridos no chão de fábrica, incluindo, mas não se limitando a:
    *   Colisões mecânicas no fuso central ou cabeçote do centro de usinagem.
    *   Quebra de ferramentas de corte (fresas, brocas, pastilhas de metal duro), suportes ou mandris.
    *   Danos no magazine de ferramentas ou sistema de refrigeração.
    *   Perda ou refugo de matéria-prima (blocos de aço, alumínio, moldes usinados de alta precisão).
    *   Tempo de ociosidade de máquina parada ou atrasos em cronogramas de entrega industrial.
3.  **Responsabilidade Final do Programador:** O usuário licenciado e a ferramentaria assumem **toda a responsabilidade civil e técnica** por qualquer G-code gravado ou modificado pelo FlowNC. É obrigatório que o operador confira as primeiras linhas do programa em modo bloco a bloco (*Single Block*) com velocidade de avanço reduzida (*Dry Run*) ao executar o programa pela primeira vez na máquina física.

---

## 2. Termos da Garantia Incondicional de 30 Dias

1.  **Garantia incondicional (`No-Questions-Asked`):** O FlowNC oferece uma garantia de devolução integral do dinheiro por **30 dias corridos** a partir da assinatura de qualquer plano pago (Pessoal ou Empresa).
2.  **Como Solicitar:** Caso a ferramenta não tenha economizado tempo significativo de preparação ou não tenha evitado erros operacionais na usinagem, o usuário ou a empresa pode solicitar o reembolso total enviando um e-mail para:
    *   `contato.flownc@gmail.com`
3.  **Processamento:** O reembolso de 100% é processado de forma eletrônica pelo gateway de pagamentos em até 5 dias úteis, sem multas, taxas administrativas ou burocracia.
4.  **Cancelamento da Assinatura Mensal:** As assinaturas recorrentes mensais podem ser canceladas a qualquer momento pelo portal do cliente. O serviço permanecerá ativo até o final do período faturado e nenhuma nova cobrança será realizada.

---

## 3. Privacidade e Proteção de Dados (LGPD no Chão de Fábrica)

As indústrias de injeção plástica e moldes tratam seus programas G-code como propriedade intelectual de altíssimo sigilo comercial. O FlowNC respeita integralmente essa necessidade:

1.  **Processamento Local Autônomo:** O FlowNC processa e edita arquivos G-code **estritamente em ambiente local** (computador Windows do usuário). O app não realiza uploads de linhas de código G-code, coordenadas ou metadados de trajetórias para a internet.
2.  **Dados Coletados Ativamente:**
    *   **Na ativação:** O e-mail, CPF/CNPJ e identificadores de hash do hardware são transmitidos de forma segura e criptografada uma única vez durante a validação ou no momento de baixar o build para vincular o arquivo `license.key`.
    *   **Coleta de Telemetria:** Nenhuma telemetria automática de uso é enviada. Eventuais relatórios de crash do sistema (*crash dumps*) contêm apenas erros do interpretador Python e são enviados apenas se o usuário optar por enviá-los voluntariamente via canal de suporte por e-mail.
3.  **Exclusão de Dados:** O usuário pode requerer a exclusão completa dos seus dados cadastrais de checkout de nossa base a qualquer momento, conforme assegurado pela Lei Geral de Proteção de Dados (LGPD).
