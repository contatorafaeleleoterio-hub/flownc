# CONTEXTO-ESTRATEGICO.md — Consolidação de Contexto e Inteligência FlowNC

> **Versão 1.0 · 2026-07-06**
> Este documento é o arquivo consolidado de inteligência estratégica do FlowNC, unificando dados de ICP, mercado, concorrência, objeções, provas e benefícios por funcionalidade.

---

## 1. ICP (Perfil do Cliente Ideal)

O público do FlowNC é dividido em duas figuras complementares que atuam no dia a dia do chão de fábrica:

### A. O Operador / Preparador / Programador CNC (O Usuário)
* **Demografia:** Majoritariamente homens (~93%), média de 34 anos, formação técnica ou ensino médio, jornada de 44h semanais (Fontes: CAGED/Portal Salário).
* **Situação Atual:** Prepara e confere programas CNC manualmente, arquivo por arquivo, no Bloco de Notas, Notepad++ ou diretamente no painel/controlador da máquina.
* **Objetivos/Sonhos:** Produtividade rápida, voltar cedo para casa sem pendências, reconhecimento profissional pela produção sem paradas, e ter um processo de trabalho menos cansativo.
* **Frustrações e Medos:** Fadiga mental por tarefas repetitivas, estresse sob pressão de tempo, medo de digitar um caractere errado e causar colisões, quebrar ferramentas de alto custo ou estragar lotes de peças.
* **Linguagem e Termos:** "fuso", "magazine", "rodar programa", "quebrar ferramenta", "peça", "chão de fábrica", "zerar a peça", "torre", "cabeçalho".
* **Estágio de Consciência:** *Problema-consciente*. Sente a dor do retrabalho e do medo do erro, mas desconhece a categoria de "editor CNC moderno e específico em português".

### B. O Dono / Gestor da Usinagem (O Decisor)
* **Demografia:** Proprietários de ferramentarias e pequenas/médias usinagens, gerentes de produção. Perfil altamente pragmático, voltado a números.
* **Situação Atual:** Sofre com tempos de setup elevados, gargalos na preparação de programas, e custos operacionais elevados de máquinas paradas aguardando liberação.
* **Objetivos/Sonhos:** Manter o fuso girando o máximo de tempo possível (incluindo turnos inteiros), reduzir gargalo de setup e eliminar retrabalhos e quebra de ferramentas caras.
* **Frustrações e Medos:** Máquina de centenas de milhares de reais ociosa ("esperando programa"), dependência de um único programador experiente, custos imprevistos com ferramentas e refugo de material.
* **Estágio de Consciência:** *Solução-consciente*. Sabe que o tempo de fuso parado custa caro e busca eficiência operacional, mas não sabe que o gargalo real está no método de preparo dos programas.

---

## 2. Mercado e Concorrência

### Contexto de Mercado
* O mercado de usinagem e máquinas-ferramenta no Brasil movimentou cerca de US$ 900M em 2024. É composto por ferramentarias e prestadores de serviços de usinagem locais.
* Há forte preferência por softwares desktop offline no chão de fábrica do Brasil por conta de internet instável no galpão e políticas rígidas de segurança da informação (TI).

### Mapeamento Concorrencial

| Concorrente | Promessa / Argumentos | Limitações / Fricções Identificadas |
|---|---|---|
| **CIMCO Edit** | Editor de código e simulação tradicional de mercado. | Comunicação emocionalmente fria, interface datada, sem foco em edição real de múltiplos arquivos em lote. |
| **Predator CNC Editor** | Editor consolidado e integrado a redes DNC. | Preço elevado (US$ 575/licença ou US$ 250/ano), foca em arquivos legados, sem edição real em lote simplificada. |
| **NCPlot** | Foco em simulação e programação Macro B. | Site estático e desatualizado, visual "anos 2000", unitário, sem persuasão comercial. |
| **G-Wizard Editor** | Foco em cálculos integrados e automação (Descontinuado). | Deixou mercado órfão de soluções que justifiquem retorno sobre investimento (ROI). |
| **Grátis (Notepad++, NC Viewer, Bloco de Notas)** | Solução padrão da oficina/fábrica por ser gratuita. | Edita um arquivo por vez, às cegas; sem preview de alterações, sem avisos de colisões ou relatório. |

---

## 3. Banco de Objeções (Motivo, Resposta e Prova)

1. **Objeção:** *"Eu já uso o Notepad++ (ou Bloco de Notas) de graça. Por que pagar?"*
   * **Motivo real:** Resistência a gastar com software quando já existe uma alternativa sem custo financeiro imediato.
   * **Resposta:** O Notepad++ edita apenas um arquivo por vez e às cegas. Com o FlowNC, você altera a pasta inteira (lote) com visualização em tempo real das alterações, recebe avisos de conflito e gera relatórios. O tempo poupado e o erro evitado cobrem o preço.
   * **Prova:** `[FALTA: Estudo de tempo comparativo cronometrado e publicado, embora tenhamos estimativa de 10-20 min manuais vs 3-10 min no FlowNC]`.

2. **Objeção:** *"Meu controlador é muito antigo. Vai funcionar?"*
   * **Motivo real:** Medo de que o código gerado pelo software não seja interpretado pela máquina legada e gere alarmes.
   * **Resposta:** O FlowNC edita arquivos de texto de código comum (G-code). Se a sua máquina lê G-code, ele funciona. O app conta com perfis por máquina que isolam as bibliotecas de códigos, evitando que comandos Fanuc caiam no programa da Siemens.
   * **Prova:** Funcionamento nativo em qualquer máquina (Fanuc, Siemens, Haas, Mazak, Romi).

3. **Objeção:** *"O setor de TI não deixa instalar programas / Não temos internet no chão de fábrica."*
   * **Motivo real:** Rigidez e burocracia de segurança da informação (TI) e infraestrutura de rede instável na fábrica.
   * **Resposta:** O FlowNC é leve, portátil (roda a partir de um arquivo .zip extraído) e funciona 100% offline. Não precisa de permissões de administrador nem de conexão com a rede após o download.
   * **Prova:** Executável testado de forma portátil, sem alteração de registro do Windows.

4. **Objeção:** *"Por que eu pagaria por isso se a minha assinatura de CAM já gera os códigos?"*
   * **Motivo real:** Acreditar que o CAM resolve toda a cadeia de alteração do código.
   * **Resposta:** O CAM gera o programa bruto, mas a adequação final à máquina da fábrica (troca de correções de ferramentas, zero-peça G54/G55, alteração de parâmetros de insertos novos) ainda é feita de forma manual na produção. O FlowNC faz essa ponte de ajuste pós-CAM em minutos para a fila inteira de arquivos.
   * **Prova:** `[FALTA: Caso de uso de cliente real documentando fluxo CAM -> Ajuste Lote -> Máquina]`.

5. **Objeção:** *"E se o software não funcionar bem para mim?"*
   * **Motivo real:** Medo de perda financeira e de ter trabalho para reverter a compra.
   * **Resposta:** Oferecemos o período Beta gratuito (até 01/09/2026) e, no lançamento, haverá período de testes sem cartão e garantia incondicional de reembolso por 30 dias.
   * **Prova:** Garantia pública registrada no contrato de copy.

---

## 4. Provas Disponíveis e Gaps

### Provas Disponíveis
* **Pesquisa GRV Software (2024):** Levantamento em 480 oficinas/fábricas brasileiras. Custo médio cobrado por hora de centro de usinagem 3 eixos é de **R$ 180 a R$ 190** em SP/MG (ancorando o custo de máquina parada entre R$ 150 e R$ 250).
* **Arquitetura offline:** Código processa localmente (garante segurança física dos programas).
* **Demo interativa:** Mockup funcional em HTML para testar a experiência visual.

### Gaps de Prova
* `[FALTA: Validação de custo real de fresa de topo/insertos quebrados em fábricas brasileiras (Estimativa atual: R$ 150 a R$ 600)].`
* `[FALTA: Depoimentos e dados reais de testadores do Beta (Proibido criar depoimentos falsos)].`
* `[FALTA: Condição de fundador formalizada pelo Mestre (o benefício comercial real do testador)].`

---

## 5. Benefícios por Funcionalidade

### 1. Edição em Lote
* **Racional:** Edita dezenas de arquivos simultaneamente (inserir bloco, substituir código, remover e renomear) em uma única operação.
* **Emocional:** Alívio imediato da fadiga mental provocada pela repetição mecânica de tarefas simples e chatas.
* **Dor Resolvida:** Retrabalho de abrir e modificar 30 arquivos individualmente no final do turno.

### 2. Painel de Conferência (Avisos e Relatório)
* **Racional:** Identifica conflitos e códigos ausentes antes da publicação e exibe relatório linha por linha do que foi alterado.
* **Emocional:** Sensação de segurança, tranquilidade e controle absoluto sobre o código antes de enviá-lo ao fuso.
* **Dor Resolvida:** Medo de quebrar ferramenta ou errar caractere que aciona alarme no meio da noite.

### 3. Editor de Código (CodeMirror 6)
* **Racional:** Realce de sintaxe colorido por família de códigos (G, M, coordenadas, comentários), pesquisa e Ctrl+G.
* **Emocional:** Conforto visual e organização do ambiente de trabalho.
* **Dor Resolvida:** Cansaço ocular ao ler e inspecionar G-code monocromático e cru no Notepad.

### 4. Biblioteca Operacional por Máquina
* **Racional:** Salva snippets e cabeçalhos em perfis de máquinas fisicamente isolados em diretórios locais.
* **Emocional:** Organização e facilidade de reutilização sem precisar recorrer a pastas soltas ou blocos de notas.
* **Dor Resolvida:** Erro de misturar blocos de códigos incompatíveis entre marcas de controladores (Fanuc vs. Siemens).
