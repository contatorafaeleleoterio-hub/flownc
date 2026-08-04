# Playbook de Vendas Corporativas e Tabela de Descontos Progressivos

> **Documento:** `07-PLAYBOOK-VENDAS-CORPORATIVAS-E-DESCONTOS.md`  
> **Status:** Proposta Comercial Aprovada  
> **Objetivo:** Orientar o fechamento de licenças do Plano Empresa por Posto com donos de ferramentaria e mold shops, definindo as faixas de desconto por volume e o processo de faturamento via CNPJ.

---

## 1. O Racional de Vendas para o Dono da Ferramentaria (ICP)

Diferente do operador (que busca alívio da fadiga de verificação e velocidade), o Decisor Comercial (Gerente ou Dono da Ferramentaria) compra **retorno financeiro, redução de riscos e controle de processos**.

### Ancoragem de ROI Industrial
-   **O Custo do Fuso Parado:** Um centro de usinagem médio cobra de **R$ 180,00 a R$ 250,00 por hora de máquina rodando**.
-   **A Dor Invisível:** Se o operador passar 15 minutos adicionais editando e verificando linha por linha de cada programa no painel da máquina ou bloco de notas a cada setup, a fábrica perde cerca de R$ 50,00 de fuso produtivo por programa.
-   **O Retorno:** O custo de um posto do FlowNC por 1 ano inteiro (R$ 490,00) é recuperado na economia de apenas **2 horas de máquina parada** acumuladas ao longo de 12 meses. O resto do ano é lucro líquido de eficiência de setup.
-   **Proteção de Ativos:** O custo de uma colisão de fuso por falta de um código de segurança (como o cancelamento de compensação G40/G80 esquecido no G-code) pode superar **R$ 100.000,00** entre manutenção do spindle e dias de máquina ociosa na oficina.

---

## 2. Tabela de Descontos Progressivos por Volume (Postos Corporativos)

O Plano Empresa cobra por **Posto de Trabalho** (cada computador onde o FlowNC é ativamente utilizado para preparar arquivos). A tabela progressiva incentiva o fechamento de pacotes para cobrir toda a equipe de programadores:

| Faixa de Postos | Preço Mensal / Posto | Preço Anual / Posto | Desconto Aplicado | Ideal Para |
| :--- | :--- | :--- | :--- | :--- |
| **1 a 4 Postos** | R$ 49,00 | R$ 490,00 | **0%** (Tabela Base) | Pequenas oficinas de usinagem e ferramentarias com até 2 programadores. |
| **5 a 9 Postos** | R$ 39,20 | R$ 392,00 | **20%** | Mold shops de médio porte e fábricas de injeção plástica. |
| **10 a 19 Postos** | R$ 34,30 | R$ 343,00 | **30%** | Ferramentarias automotivas e usinagens de autopeças seriadas. |
| **20+ Postos** | R$ 29,40 | R$ 294,00 | **40%** (Desconto Máximo) | Grandes sistemistas da cadeia industrial e ferramentarias de autopeças. |

---

## 3. Fluxo de Faturamento CNPJ (Processo de Vendas Tradicional)

Grandes ferramentarias raramente utilizam cartões de crédito corporativos para compras de baixo ticket devido a políticas de governança e contabilidade. Para mitigar essa fricção e acelerar as vendas B2B, o processo segue a rotina tradicional do setor industrial brasileiro:

```
[Prospecção/Indicação] --> [Reunião Curta / Demo da Edição em Lote]
  --> [Envio de Proposta Formal em PDF (Validade 15 dias)]
  --> [Aprovação da Proposta pela Diretoria] --> [Emissão de Ficha de Cadastro CNPJ]
  --> [Emissão de Nota Fiscal de Serviços (NFS-e) + Boleto Bancário]
  --> [Prazo de Faturamento: 15 ou 30 dias de prazo de pagamento]
  --> [Envio das Chaves de Ativação (license.key) por e-mail]
```

### Detalhes Operacionais do Processo:
1.  **Faturamento Mínimo:** O fluxo por boleto faturado em 15/30 dias é restrito para fechamentos de pacotes anuais de **5 postos ou mais** (Faturamento anual mínimo de R$ 1.960,00). Contratos menores (1 a 4 postos) devem ser contratados via cartão de crédito ou PIX diretamente no checkout da plataforma de autoatendimento.
2.  **Nota Fiscal (NFS-e):** A nota fiscal de licenciamento de software deve ser emitida contendo a CNAE apropriada (ex.: *Licenciamento de programas de computador não-customizáveis*), garantindo a conformidade fiscal necessária para a escrituração contábil da ferramentaria.
3.  **Renovação Automática:** A proposta anual inclui uma cláusula de aviso prévio de renovação de 30 dias. O boleto do ano subsequente é emitido automaticamente com 15 dias de antecedência do término da licença em vigor.
