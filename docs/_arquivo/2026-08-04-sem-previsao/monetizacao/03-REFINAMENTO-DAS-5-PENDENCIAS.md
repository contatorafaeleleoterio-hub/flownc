# Refinamento, Análise Técnica e Validação das 5 Pendências de Monetização

> **Data do Estudo:** 2026-07-12 · **Status:** Proposta Canônica de Validação Pronta para Decisão do Mestre
> **Objetivo:** Destravar as 5 pendências listadas em `PRECIFICACAO.md` e `14-COPY-DOIS-CENARIOS.md`, apresentando a viabilidade técnica, impacto de UX, riscos e a **Recomendação Canônica** para cada item.

---

## 1. Pendência 1 — Valores Exatos dos Planos (R$ 29 Pessoal vs. R$ 49 Empresa)

### Diagnóstico e Análise de Mercado
- **Ancoragem em Dólar:** Concorrentes cobram entre **US$ 250 e US$ 3.629/ano** (CIMCO, NCPlot, Predator). Em reais, isso representa de R$ 1.350 a R$ 20.000 por ano.
- **Psicologia do Operador (Plano Pessoal):** O operador de usinagem ganha, em média, de R$ 3.000 a R$ 6.000/mês. Um valor superior a R$ 50/mês gera atrito na aprovação do orçamento pessoal. R$ 29/mês representa **menos de R$ 1,00 por dia**, ficando na zona de "compra por impulso/alívio operacional sem pedir ao chefe".
- **Psicologia do Dono (Plano Empresa):** Para uma ferramentaria, a hora-máquina custa entre R$ 180 e R$ 250 (Pesquisa GRV 2024). A economia de apenas **15 minutos de fuso parado no mês** paga a licença do ano inteiro de um posto (R$ 490/ano).

### Recomendação Canônica para Travamento (✔ Aprovado para Venda Pós-Beta)
- **Plano Pessoal (Autônomo / Programador):** **R$ 29/mês** (recorrente) ou **R$ 290/ano** (à vista/parcelado no cartão — equivale a 2 meses grátis: 10 × R$ 29).
- **Plano Empresa (Por Posto de Trabalho):** **R$ 49/mês por posto** ou **R$ 490/ano por posto**.
  - *Desconto progressivo de volume para fábrica:* Pacotes a partir de **5 postos** recebem 20% de desconto (caindo para **R$ 39/posto/mês** ou **R$ 390/posto/ano**).

---

## 2. Pendência 2 — Regras e Vantagens Exclusivas do Fundador (Beta Testers)

### Diagnóstico e Viabilidade Técnica
- Os usuários que estão testando o FlowNC durante o Beta Aberto (ativo até **01/09/2026**) são os embaixadores que estão fornecendo os relatórios e validando a ferramenta em máquinas reais (Fanuc, Siemens, Haas, Mazak).
- Se no dia 01/09/2026 o software expirar (`beta_guard.py`) e exigir pagamento de mensalidade sem nenhum reconhecimento, o sentimento de lealdade se converte em frustração.

### Recomendação Canônica para Travamento (✔ Condição de Fundador)
- **O que é:** Um **selo e chave digital vitalícia (`Founder License`)** concedida ou vendida com condição única para quem testou e rodou o FlowNC no beta até 01/09/2026.
- **Opção A (Recomendada — Conversão em Receita Inicial de Lançamento):**
  - Para quem usou o Beta, oferecer a **Licença Vitalícia Pessoal do Fundador** por um pagamento único de **R$ 290,00** (o valor de 1 ano do plano Pessoal).
  - O usuário paga uma única vez e garante o FlowNC **para sempre** na sua bancada, com todas as atualizações da v4.x, sem mensalidade e sem expiração futura no arquivo de metadados (`flownc_meta.json`).
- **Opção B (Para PMEs/Fábricas que foram Beta Testers):**
  - **1º ano com 50% de desconto** na Licença Empresa por Posto (R$ 24,50/posto/mês no primeiro ano).

---

## 3. Pendência 3 — Limite do Tier Grátis Pós-Beta (`Predator Light Model`)

### Diagnóstico e Viabilidade Técnica no Motor (`flownc/core/`)
- Pós-01/09/2026, é necessário manter uma porta de entrada grátis para aquisição contínua de novos operadores (funil vitalício).
- Se o plano grátis for muito restrito (ex.: não salvar), ninguém usa. Se for amplo demais, canibaliza o Plano Pessoal de R$ 29.
- O motor de lote (`core/inplace_save.py` e bridge `web_bridge.py`) já manipula listas de arquivos e pode verificar o tamanho da fila com um simples `if len(selected_paths) > FREE_TIER_MAX_FILES:`.

### Recomendação Canônica para Travamento (✔ Regra do Tier Grátis)
- **Trava de Quantidade de Arquivos (Lote):** No Tier Grátis, o usuário pode abrir, editar e verificar **até no máximo 5 programas G-code por lote (execução simultânea)**.
  - *Comportamento na UI:* Se o operador marcar 6 ou mais arquivos e clicar em "Executar" ou "Conferir", a bridge exibe um modal limpo: *"O plano Grátis processa até 5 programas por vez. Para processar lotes ilimitados de 30, 50 ou 100 arquivos simultâneos, ative o Plano Pessoal por R$ 29/mês."*
- **Preservação Total da Qualidade e Segurança:** O Tier Grátis **mantém** o Linter, o SHA-256 e os relatórios para esses 5 arquivos. Nunca degradamos a segurança do fuso para forçar venda.

---

## 4. Pendência 4 — Portabilidade da Licença Pessoal entre Empregadores

### Diagnóstico e Impacto de Vendas
- O programador ou preparador de CNC no Brasil costuma mudar de empresa com frequência ou prestar consultoria/serviços de preparação para mais de uma ferramentaria.
- Se a licença for amarrada ao endereço MAC ou hardware rígido de uma única máquina da fábrica, o operador fica com medo de pagar do próprio bolso e perder o software ao trocar de emprego.

### Recomendação Canônica para Travamento (✔ Licença Pessoal Portátil)
- **Regra de Negócio:** A licença do **Plano Pessoal** pertence ao **profissional (CPF / e-mail)**, não ao CNPJ da empresa onde ele trabalha no momento.
- **Mecanismo de Ativação Offline-Tolerante:**
  - O usuário recebe um **Arquivo de Licença Digital (`license.key`)** assinado criptograficamente contendo `{email, plano: "pessoal", validade, assinatura}`.
  - Ele pode carregar esse arquivo no seu pendrive junto com o executável portátil do FlowNC (`FlowNC.exe`) e rodar em qualquer computador Windows onde estiver trabalhando no turno, desde que seja de **uso individual e simultâneo único** (não pode compartilhar o mesmo arquivo de licença com 10 colegas na mesma rede).
  - Isso transforma o FlowNC na "ferramenta de bolso" do operador, fortalecendo o argumento da copy: *"A ferramenta é sua, em qualquer fábrica onde você trabalhar."*

---

## 5. Pendência 5 — Política de Garantia e Reembolso/Cancelamento

### Diagnóstico e Segurança Jurídica/Comercial
- Para eliminar 100% da objeção de risco no Cenário 2 ("E se eu assinar e não gostar ou mudar de ideia?"), o Código de Defesa do Consumidor (CDC) exige 7 dias para compras online, mas softwares de alta conversão oferecem prazos maiores como demonstração de confiança.

### Recomendação Canônica para Travamento (✔ Garantia 30 Dias)
- **Garantia Incondicional de 30 Dias (`No-Questions-Asked`):**
  - Se o operador ou a fábrica assinar qualquer plano pago (Pessoal ou Empresa) e, dentro de 30 dias corridos, não sentir que o tempo economizado e a segurança de conferência justificam o investimento, basta enviar um único e-mail para `contato.flownc@gmail.com` solicitando o cancelamento.
  - O reembolso de 100% do valor pago é processado sem multas, sem burocracia e sem questionamento.
- **Política de Cancelamento da Assinatura Mensal:**
  - Cancelamento a qualquer momento, sem fidelidade forçada. O usuário continua utilizando até o final do período pago.

---

## 6. Resumo Executivo para Validação Imediata do Mestre

| Pendência | Proposta Canônica Recomendada | Ação Técnica / Copy |
| :--- | :--- | :--- |
| **1. Valores** | **R$ 29/mês (Pessoal)** · **R$ 49/mês/posto (Empresa)** | Travar em `PRECIFICACAO.md` e placeholders do `14-COPY`. |
| **2. Fundador** | **Licença Pessoal Vitalícia por R$ 290** (ou 50% desc. no 1º ano Empresa) para testadores beta até 01/09/2026. | Criar verificação de chave `founder` no `beta_guard.py`. |
| **3. Tier Grátis** | **Máximo de 5 programas G-code por lote** com verificação e SHA-256 intactos. | Adicionar `if len(paths) > 5` na ponte `web_bridge.py` pós-beta. |
| **4. Portabilidade** | Licença Pessoal é do **CPF/profissional**, rodando via `license.key` portátil no pendrive em qualquer fábrica. | Confirmar linha *"A ferramenta é sua, em qualquer fábrica"* no D5-C da copy. |
| **5. Garantia** | **30 dias de devolução 100% incondicional** e cancelamento sem fidelidade. | Inserir na microcopy e no rodapé do Cenário 2. |
