# Política de Suporte Técnico e Níveis de Serviço (SLA)

> **Documento:** `10-POLITICA-DE-SUPORTE-E-SLA.md`  
> **Status:** Proposta de Operação Aprovada  
> **Objetivo:** Definir os canais de atendimento técnico de suporte, os tempos de primeira resposta e resolução (SLA) estruturados por plano (Grátis vs. Pago) e as regras para liberação de patches corretivos emergenciais do linter.

---

## 1. Canais e Níveis de Serviço (SLA) por Plano

O suporte técnico do FlowNC é dimensionado de acordo com o plano do usuário, garantindo prioridade e agilidade máxima para quem sustenta a continuidade operacional das ferramentarias:

| Canal e Regra de SLA | Plano Grátis | Plano Pessoal (R$ 29) | Plano Empresa (R$ 49/posto) |
| :--- | :--- | :--- | :--- |
| **Canais de Contato** | E-mail técnico e base de conhecimento online. | E-mail prioritário e canal direto de WhatsApp Business. | WhatsApp Business dedicado da ferramentaria e e-mail corporativo. |
| **Horário de Atendimento** | Sem compromisso de horário (fila de triagem). | Horário comercial padrão de fábrica: **07:00 às 17:00** (Fuso de Brasília, seg-sex). | Horário de chão de fábrica: **07:00 às 17:00** (seg-sex), com plantão de urgência aos sábados (08:00 às 12:00). |
| **SLA de 1ª Resposta** | Até **48 horas úteis**. | Até **4 horas úteis**. | Até **2 horas úteis**. |
| **SLA de Resolução Técnica** | Sem garantia de prazo (incluído no backlog geral). | Até **24 horas úteis** para problemas de licenciamento. | Até **8 horas úteis** para incidentes críticos de licenciamento ou bloqueios. |

---

## 2. Protocolo de Suporte via WhatsApp Business (Chão de Fábrica)

1.  **WhatsApp como Canal de Preferência:** Operadores de usinagem trabalham em pé diante do centro de usinagem e preferem tirar fotos/gravar pequenos vídeos da tela da máquina ou do painel do app pelo celular para demonstrar o problema, em vez de abrir tickets burocráticos ou enviar e-mails.
2.  **Triagem Automática:** O robô de triagem do WhatsApp Business do FlowNC autentica o usuário solicitando o e-mail cadastrado ou CPF/CNPJ. Se for detectado cadastro nos planos Pessoal ou Empresa, a conversa é imediatamente encaminhada com prioridade para a fila do técnico de suporte humano.

---

## 3. SLA de Correção do Motor do Linter (Falsos Positivos Críticos)

O Linter e verificador textual é a ferramenta central de prevenção de acidentes e colisões de fuso. Se o linter apresentar um falso positivo persistente em um dialeto CNC legítimo (por exemplo, travar um bloco de código Fanuc perfeitamente válido), o operador fica impossibilitado de rodar seus programas na máquina e o software perde credibilidade de engenharia.

### Regras de Correção Emergencial do Linter:
1.  **Abertura do Chamado:** O usuário pagante envia o trecho do arquivo G-code que causou a inconsistência no linter via WhatsApp ou e-mail.
2.  **Análise do Dialeto:** A engenharia do FlowNC simula localmente a árvore de análise sintática contra a especificação do fabricante da máquina (Fanuc/Siemens/Haas/Mazak).
3.  **Liberação do Patch (SLA 24 Horas):** Se o erro do linter for classificado como **Falso Positivo Crítico Impeditivo**, a equipe tem o compromisso de liberar uma atualização corretiva (nova versão menor ou arquivo de definição de dialeto corrigido) em até **24 horas úteis** a partir da confirmação do bug.
4.  **Notificação de Atualização:** Clientes corporativos recebem uma notificação direta no painel do app com link de atualização direta do arquivo portátil `FlowNC.exe` contendo a correção.
