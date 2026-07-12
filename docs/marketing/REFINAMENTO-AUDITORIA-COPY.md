# REFINAMENTO-AUDITORIA-COPY.md — Relatório e Refinamento de Copy do FlowNC

> **Versão 1.0 · 12 de Julho de 2026**
> Este documento consolida a análise detalhada da [AUDITORIA-360.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md) e apresenta o refinamento prático de copy.
> Abaixo, constam o relatório analítico e as sugestões de alteração organizadas na ordem sequencial da página de vendas (do Bloco 1 ao Bloco 9), contendo duas versões alternativas para cada item de copy, prontas para aprovação do Mestre e posterior implementação no site.

---

## 1. RELATÓRIO ANALÍTICO DA AUDITORIA

Após analisar a [AUDITORIA-360.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md), identificamos que o principal ponto de atrito da copy atual do FlowNC é o **desalinhamento entre o que o app faz hoje e o que a página promete**, associado a **fricções psicológicas na hora de baixar o software**.

### Principais Diagnósticos de Refinamento:
1. **Ajuste de Categoria:** A transição do termo vago "Editor CNC em lote" para a categoria comercial reconhecida **"Editor CNC"** (com a edição em lote atuando como o diferencial de proposta de valor) foi iniciada, mas precisa ser uniformizada.
2. **Redução de Fricção no Download:** O guia de SmartScreen atual assusta o visitante no momento exato em que ele clica para baixar, exibindo instruções que mimetizam erros graves do Windows. Esse aviso precisa ser simplificado, suavizado e idealmente movido para a página de pós-cadastro/sucesso.
3. **Credibilidade sem Depoimentos:** Como um software novo em Beta, a falta de depoimentos de terceiros é natural. A melhor forma de combater o ceticismo é a **Transparência Radical**, convidando o usuário a um teste local livre de riscos, além de amarrar o benefício de "Fundador" a uma vantagem comercial concreta e explícita (desconto definitivo).
4. **Ancoragem de ROI Realista:** Os valores de hora-máquina parada e quebra de fresa de topo precisam ter referências claras de mercado brasileiro para não parecerem números inflados ("papo de vendedor").

---

## 2. SUGESTÕES DE COPY REFINADAS (BLOCO A BLOCO)

Abaixo estão listadas as sugestões de copy na ordem correta de exibição da página de vendas, fornecendo **2 versões refinadas para cada item** com base nos problemas identificados na auditoria.

### BLOCO 1: HERO (ATENÇÃO)
*Nota Original: 8.5 / 10 · Foco: Padronizar a categoria e remover o termo ambíguo "Trial" da barra de navegação.*

#### Item 1.1: Badge de Status na Navbar (Substituição de "Trial v4.0")
* **Problema:** O termo "Trial" sugere limitação de tempo ou de recursos pagos de forma agressiva. No beta atual, o ideal é focar na gratuidade e abertura dos testes.
* **Versão A (Foco em Gratuidade):**
  ```text
  Beta Grátis v4.0
  ```
* **Versão B (Foco em Desenvolvimento Aberto):**
  ```text
  Beta Aberto v4.0
  ```

#### Item 1.2: Kicker da Hero (Acima da Headline)
* **Problema:** Alinhar a categoria oficial do software e a sua proposta de valor principal.
* **Versão A (Foco em Edição em Lote):**
  ```text
  Editor CNC com Edição em Lote · 100% em português
  ```
* **Versão B (Foco em Produtividade):**
  ```text
  O primeiro Editor CNC projetado para editar múltiplos programas de uma só vez
  ```

---

### BLOCO 2: PROBLEMA / DOR
*Nota Original: 9.0 / 10 · Foco: Substituição do termo "oficina" por "fábrica" e melhoria do Card 1 para evitar repetição rasa da headline.*

#### Item 2.1: Parágrafo de Storytelling (Abertura da Seção)
* **Problema:** O termo "oficina" desvaloriza o tamanho industrial do cliente-alvo que possui centros de usinagem e tornos automáticos.
* **Versão A (Foco na Fábrica):**
  ```text
  Toda fábrica conhece essa cena: a máquina tem magazine para virar o turno sozinha, mas a fila de programas nunca está pronta. Preparar e conferir tudo no Bloco de Notas dá tanto trabalho — e tanto medo de deixar passar erro — que o operador empurra para depois. Resultado: um equipamento de centenas de milhares de reais parado, esperando texto.
  ```
* **Versão B (Foco no Gargalo de Setup):**
  ```text
  Qualquer gerente de produção CNC conhece essa dor: o setup da máquina está pronto e o magazine montado, mas o fuso não gira porque a fila de programas G-code está travada na preparação. Fazer ajustes manuais arquivo por arquivo gera um atraso invisível que consome a margem do turno.
  ```

#### Item 2.2: Texto do Card 1 (Originalmente "Máquina esperando programa")
* **Problema:** Evitar repetir o argumento da Hero, focando na dor da fadiga operacional de abrir arquivos um por um.
* **Versão A (Foco no Gargalo de Preparação):**
  ```text
  Fila de Programas Atrasada — O magazine da máquina está montado e ela poderia emendar uma usinagem na outra a noite inteira. Mas a lentidão em ajustar cabeçalhos e coordenadas de forma manual acumula arquivos pendentes, e o fuso acaba ficando desligado.
  ```
* **Versão B (Foco na Subutilização do Equipamento):**
  ```text
  Capacidade de Máquina Desperdiçada — Sua empresa investe alto em tecnologia de usinagem rápida, mas o programador perde horas abrindo, editando e salvando dezenas de arquivos G-code de forma sequencial no Bloco de Notas.
  ```

---

### BLOCO 3: SOLUÇÃO
*Nota Original: 8.0 / 10 · Foco: Alinhar a biblioteca por máquina (usuário precisa cadastrar os seus) e desarmar a expectativa de linter em tempo real (roadmap).*

#### Item 3.1: Texto do Pilar 3.4 (Biblioteca por Máquina)
* **Problema:** O texto atual sugere que a biblioteca já vem 100% preenchida para todos os comandos, gerando frustração. Deve focar na facilidade de organizar os próprios padrões.
* **Versão A (Foco em Organização e Cadastro):**
  ```text
  Crie sua Biblioteca por Máquina — Cadastre e organize os cabeçalhos, sub-rotinas e ciclos G-code específicos da sua fábrica no perfil correspondente de cada máquina. Mude o seletor no topo do app e tenha seus snippets sempre à mão.
  ```
* **Versão B (Foco em Padronização de Setup):**
  ```text
  Padronize seus Códigos e Snippets — Salve seus blocos de código usuais separando-os por máquina. Ao alternar o perfil no FlowNC, a biblioteca certa carrega instantaneamente, evitando que comandos Fanuc se misturem com sintaxes Siemens ou Haas.
  ```

#### Item 3.2: Texto do Pilar 3.2 (Conferência / Prevenção de Erros)
* **Problema:** Mitigar o risco do usuário achar que o app possui validação física/linter em tempo real no beta, reforçando que o app avisa sobre inconsistências de regras definidas nas substituições.
* **Versão A (Foco em Verificação Visual e Chips):**
  ```text
  Validação Pré-Escrita por Chips — O FlowNC analisa as substituições configuradas e destaca em cor âmbar qualquer inconsistência ou falta de código antes de alterar o disco. Você confere as modificações lado a lado no relatório visual.
  ```
* **Versão B (Foco em Segurança das Alterações):**
  ```text
  Avisos de Conflito de Substituição — Se uma alteração planejada conflitar com o código existente ou se o padrão não for localizado no arquivo, o sistema alerta você antes de gravar. É a segurança de que o lote inteiro será gravado com precisão.
  ```

---

### BLOCO 4: ROI / ECONOMIA
*Nota Original: 7.5 / 10 · Foco: Ancorar os valores de mercado de hora-máquina e custo de ferramenta no Brasil com dados verificáveis.*

#### Item 4.1: Texto do Card 1 (Hora-Máquina Parada)
* **Problema:** Explicar a origem dos números de R$ 150-250 de forma confiável para gestores de usinagem.
* **Versão A (Foco na Pesquisa Oficial GRV):**
  ```text
  Custo da Máquina Parada — O valor cobrado pela hora de um centro de usinagem 3 eixos no Brasil varia de R$ 150 a R$ 250 (dados nacionais da pesquisa GRV Software), dependendo da complexidade do setor. Cada hora de fuso parado esperando a preparação manual lenta de programas é receita direta de faturamento que deixa de entrar.
  ```
* **Versão B (Foco no Custo Ocioso do Fuso):**
  ```text
  Fuso Parado custa caro — Manter um equipamento industrial ocioso custa, em média, R$ 180 por hora. O tempo gasto revisando manualmente uma fila de 30 programas no Bloco de Notas custa mais caro para a fábrica do que o valor de licenças de software modernas.
  ```

#### Item 4.2: Texto do Card 2 (Quebras de Ferramenta)
* **Problema:** Validar e dar contexto técnico real ao custo estimado da fresa de topo (R$ 150-600) para não parecer inflado.
* **Versão A (Foco em Custos Reais de Ferramental):**
  ```text
  Evite Colisões e Quebras Caras — Um zero digitado errado ou uma coordenada trocada no Bloco de Notas pode colidir a máquina e quebrar ferramentas de alto desempenho. Fresas de metal duro e insertos especiais variam de R$ 150 a R$ 600 na usinagem nacional. O FlowNC avisa sobre inconsistências antes que o código vá para a máquina.
  ```
* **Versão B (Foco na Proteção de Setup e Ferramentas):**
  ```text
  Proteja seu Setup Industrial — Erros de digitação em lote podem danificar ferramentas caras (pastilhas e fresas comuns de metal duro custam de R$ 90 a R$ 300) e estragar a peça de trabalho no fuso. Visualizar as alterações de código em tela dupla elimina o risco de erros tipográficos.
  ```

---

### BLOCO 6: PROVAS / CONVITE DE FUNDADOR
*Nota Original: 6.0 / 10 · Foco: Combater a falta de depoimentos com honestidade transparente e definir de forma clara a vantagem de fundador (desconto pós-beta).*

#### Item 6.1: Headline do Bloco 6
* **Problema:** Capturar a atenção do usuário com transparência radical e sem promessas vagas.
* **Versão A (Foco em Transparência Técnica):**
  ```text
  Sem depoimentos fabricados. A prova é o código rodando na sua tela.
  ```
* **Versão B (Foco em Valorização do Testador):**
  ```text
  Ajude a moldar o FlowNC e garanta sua condição exclusiva de Membro Fundador
  ```

#### Item 6.2: Texto de Storytelling da Seção
* **Problema:** Explicar de forma honesta que o software é novo e estruturar o benefício comercial permanente de quem participa do Beta.
* **Versão A (Foco em Transparência de Teste e Desconto Permanente):**
  ```text
  O FlowNC é um software novo, criado no Brasil para livrar programadores e operadores da rotina cansativa do Bloco de Notas. Como não acreditamos em avaliações forjadas ou falsos contadores de download, preferimos que você comprove o resultado. Copie uma pasta de testes com seus programas, configure uma alteração em lote no app e compare. Em troca do seu feedback sincero por e-mail, garantimos a você 50% de desconto vitalício na aquisição da versão comercial.
  ```
* **Versão B (Foco em Co-criação e Vantagem Comercial de Lançamento):**
  ```text
  Os editores de código técnicos tradicionais são em inglês, caros e feitos por empresas que não conhecem o dia a dia da usinagem brasileira. O FlowNC está sendo programado aqui, ouvindo operadores reais. Ao baixar a versão Beta gratuita, você nos ajuda a achar bugs e sugerir melhorias. Como agradecimento, você se torna um Membro Fundador e garante o direito de adquirir as licenças permanentes de produção pela metade do preço no lançamento oficial.
  ```

---

### BLOCO 7: FAQ (PERGUNTAS FREQUENTES)
*Nota Original: 8.5 / 10 · Foco: Esclarecer o preço pós-beta e remover falsas expectativas de tradução automática de dialetos CNC no momento.*

#### Item 7.1: Resposta para "Quanto vai custar depois do beta?"
* **Problema:** A resposta atual é muito vaga, gerando desconfiança de preço abusivo no futuro.
* **Versão A (Comparação com Ferramental):**
  ```text
  Nosso compromisso é manter o FlowNC acessível para o chão de fábrica brasileiro. O valor da licença mensal será inferior ao preço de uma fresa de topo média de metal duro. Além disso, todos os testadores que enviarem feedback durante o Beta receberão uma condição especial permanente de fundador com 50% de desconto vitalício na assinatura.
  ```
* **Versão B (Transparência de Preço por Utilização):**
  ```text
  A versão Beta é gratuita para uso e teste. A assinatura comercial final será anunciada com antecedência e terá um custo extremamente baixo, que se paga na primeira hora de fuso de máquina economizada. Os membros fundadores que participarem desta etapa de testes terão desconto exclusivo garantido de lançamento.
  ```

#### Item 7.2: Resposta para "Funciona com a minha máquina?"
* **Problema:** Evitar dar a entender que há tradução ativa de código de uma máquina para outra no v4 (que ainda é roadmap).
* **Versão A (Foco em G-code padrão e Organização):**
  ```text
  Sim. Se a sua máquina lê programas em formato texto padrão com códigos G e M (Fanuc, Haas, Siemens, Mazak, Romi, etc.), o FlowNC é compatível. O software permite criar perfis específicos para você organizar os cabeçalhos e regras de escrita corretas para cada máquina da sua fábrica, sem misturar os códigos.
  ```
* **Versão B (Foco em Compatibilidade de Arquivos Texto):**
  ```text
  O FlowNC funciona com qualquer código G-code armazenado em formato de texto comum. Ele atua como um editor robusto que respeita a sintaxe inserida por você. Ao configurar perfis separados para cada centro de usinagem ou torno, você garante que as alterações em lote respeitem as particularidades de sintaxe do respectivo controlador.
  ```

---

### BLOCO 8: OFERTA BETA + FORMULÁRIO
*Nota Original: 7.0 / 10 · Foco: Suavizar o guia de instalação SmartScreen para evitar sustos de segurança e resolver a captura de lead no mobile.*

#### Item 8.1: Introdução/Instruções do Guia SmartScreen
* **Problema:** A linguagem atual simula telas azuis de erro do Windows e assusta o operador antes mesmo de ele baixar o ZIP. O aviso deve ser tratado como um procedimento normal e amigável para programas novos.
* **Versão A (Foco em Procedimento Padrão de Software Novo):**
  ```text
  Nota de Instalação Rápida: Como o FlowNC é um software independente em fase beta e roda 100% offline (sem coletar ou enviar dados pela internet), o Windows SmartScreen ou seu navegador podem solicitar uma confirmação padrão na primeira execução. Isso é normal para aplicativos novos. Basta clicar em "Mais informações" e selecionar "Executar assim mesmo" para iniciar.
  ```
* **Versão B (Foco em Segurança Local e Suporte Amigável):**
  ```text
  Primeira vez abrindo? O Windows protege o sistema contra programas novos que ainda não possuem assinaturas digitais pagas de grandes corporações. O FlowNC é seguro, livre de vírus e roda localmente. Para abrir, clique em "Mais informações" no aviso azul do SmartScreen e depois em "Executar assim mesmo". Não esqueça de extrair o arquivo ZIP antes de rodar.
  ```

#### Item 8.2: Texto de Chamada do Formulário Mobile (`site/mobile.html`)
* **Problema:** A versão mobile estava vazando leads ao permitir baixar o ZIP diretamente sem cadastrar e-mail, e a mensagem precisava ser clara sobre o fato do app rodar apenas no PC (Windows).
* **Versão A (Foco em Enviar o Link para o Computador):**
  ```text
  O FlowNC é um software para computador (Windows). Digite seu e-mail abaixo para participar do Beta gratuito e enviaremos o link de download direto para sua caixa de entrada, facilitando a abertura no seu PC de trabalho.
  ```
* **Versão B (Foco em Enviar o Instalador Portátil):**
  ```text
  Digite seu e-mail abaixo para liberar seu acesso ao Beta. Você receberá o link do instalador portátil no seu e-mail para baixar diretamente no computador da sua fábrica.
  ```

---

### BLOCO 9: FECHAMENTO & RODAPÉ
*Nota Original: 8.0 / 10 · Foco: Melhorar o kicker para focar na produtividade (fuso girando) e adicionar links para Termos de Uso no rodapé.*

#### Item 9.1: Kicker de Fechamento (Seção de Rodapé)
* **Problema:** O kicker atual "Volte pra produção" pode ser refinado para usar o vocabulário recomendado do chão de fábrica (fuso girando).
* **Versão A (Foco em Fuso Girando):**
  ```text
  Mais fuso girando, menos tempo digitando.
  ```
* **Versão B (Foco em Equipamento Produzindo):**
  ```text
  Mantenha suas máquinas usinando e deixe o Bloco de Notas no passado.
  ```

#### Item 9.2: Texto da Barra de Rodapé (Metadados e Links)
* **Problema:** Falta de links explícitos e termo "Trial" incorreto. Devem ser listados termos legais em conformidade com o site.
* **Versão A (Foco em Beta e Transparência Legal):**
  ```text
  FlowNC v4.0 · Editor CNC em Beta Gratuito · contato.flownc@gmail.com · Joinville, SC — Brasil · [Termos de Uso](file:///site/termos.html) · [Política de Privacidade](file:///site/privacidade.html) · © 2026 Rafael Eleotério.
  ```
* **Versão B (Foco em Licenciamento Local):**
  ```text
  FlowNC v4.0 · Licença Beta Aberto (Software Local) · contato.flownc@gmail.com · [Termos e Condições](file:///site/termos.html) · [Política de Privacidade](file:///site/privacidade.html) · © 2026 Rafael Eleotério · Todos os direitos reservados.
  ```
