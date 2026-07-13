# Plano de Retenção e Prevenção de Churn

> **Documento:** `08-PLANO-RETENCAO-E-PREVENCAO-DE-CHURN.md`  
> **Status:** Proposta Operacional Aprovada  
> **Objetivo:** Estabelecer mecanismos de retenção de usuários pagantes e prevenção de cancelamentos, com foco especial em reter ferramentarias através de carências flexíveis tolerantes a falhas de faturamento contábil.

---

## 1. O Período de Carência Offline (`Grace Period` de 7 Dias)

### O Problema do SaaS B2B Tradicional
Softwares SaaS comuns bloqueiam o acesso do usuário no primeiro minuto de falha de cobrança. Na indústria de moldes e usinagem, isso é catastrófico: se o departamento financeiro da fábrica atrasar a liberação de um boleto por 2 dias, o programador CNC fica bloqueado de processar seus lotes de arquivos, paralisando a linha de usinagem e gerando atritos graves com a marca.

### A Solução do FlowNC (Carência de 7 Dias)
Para evitar interrupções operacionais e garantir a satisfação, o motor local de licenciamento implementa um **Grace Period de 7 dias corridos** após o término da validade do arquivo `license.key`:

```
Validade da Licença Expirada (Dia 0) 
  --> [Modo Carência Ativo por 7 Dias]
  --> [Lote Ilimitado Mantido Operacional] 
  --> [Notificação de Alerta Amarela Não Bloqueante no Boot]
  --> Fim da Carência (Dia 8) --> [Trava de Lote Ativada (Máximo 5 arquivos)]
```

*   **UX do Alerta de Carência:** Uma barra amarela superior discreta é exibida no boot do painel: *"Assinatura pendente de renovação. O processamento em lote ilimitado continuará ativo por mais X dias em modo de carência para não parar a sua produção. Regularize sua licença pessoal ou corporativa."*
*   **Zero Bloqueio Intrusivo:** Nunca interromper uma operação em lote em andamento. O bloqueio (retorno ao limite grátis de 5 arquivos por lote) só é validado no momento em que o usuário inicia uma nova fila de processamento após o término completo dos 7 dias de carência.

---

## 2. Padrões de Notificação de Renovação Respeitosos

1.  **Aviso Antecipado Discreto:** Nos últimos **10 dias** antes do vencimento anual ou mensal, o rodapé ou sidebar da UI exibirá um aviso simples em texto cinza: *"Sua assinatura renova em X dias"*.
2.  **Sem Bloqueio de Tela Dinâmico (Anti-PopUp):** É expressamente proibido disparar modais pop-ups obstrutivos que interrompam a escrita ou inspeção de arquivos G-code pelo operador no meio do seu turno de trabalho. As mensagens de aviso devem ser posicionadas em áreas periféricas ou restritas às telas de "Sobre" e "Configurações de Licença", surgindo apenas na inicialização do software.

---

## 3. Fluxo de Cancelamento e Pesquisa de Resgate (Churn)

Quando um usuário pessoal ou corporativo solicitar o cancelamento da recorrência, o fluxo de saída será direto, sem barreiras ocultas ou "dark patterns", coletando feedback valioso para prevenção de churn futuro:

1.  **Cancelamento em 1 Clique:** O botão de cancelamento fica acessível no portal da conta, sem necessidade de telefonemas ou chats cansativos.
2.  **Pesquisa Rápida de feedback (Churn Survey):** No momento do cancelamento, o usuário é convidado a responder uma única pergunta de múltipla escolha com as dores reais do chão de fábrica:
    *   *“Qual o principal motivo do cancelamento?”*
        *   ( ) Não usino mais programas CNC / Mudei de área de atuação.
        *   ( ) As máquinas estão sem volume de produção/ociosas no momento.
        *   ( ) O linter/verificador deu falsos positivos persistentes com o meu comando (Fanuc/Siemens).
        *   ( ) Achei o custo de R$ 29 ou R$ 49 alto para o meu orçamento atual.
        *   ( ) Migrei para outro editor/software concorrente (indique qual nas observações).
3.  **Ações Automatizadas com Base na Resposta:**
    *   **Se a dor for preço (Pessoal):** Oferecer automaticamente a opção de migrar para a assinatura semestral com desconto adicional ou prorrogação de 15 dias de carência extra para testes.
    *   **Se a dor for falha técnica/dialeto:** O e-mail de feedback é enviado diretamente ao suporte com tag de alta prioridade para o programador entrar em contato e analisar a sintaxe do dialeto do cliente, buscando lançar um patch rápido.
