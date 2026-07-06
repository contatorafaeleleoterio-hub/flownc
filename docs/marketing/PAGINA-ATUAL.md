# PAGINA-ATUAL.md — Estrutura e Textos da Página de Vendas (FlowNC v4.0)

> **Versão 1.0 · 2026-07-06**
> Este documento divide os textos da página de vendas atual (base: `01-COPY-PAGINA.md` v2.0) em blocos lógicos estruturados para fins de auditoria e revisão.

---

## Bloco 1: Hero (Atenção)

* **Contexto Visual:** Fundo azul-escuro com G-code sutil. Imagem de destaque da tela de Edições em Lote do FlowNC no tema claro com chips laranja e botão Executar.
* **Textos:**
  * **Kicker:** *Editor CNC moderno · 100% em português*
  * **H1 (v1 no ar):** *Sua máquina foi feita pra rodar a noite inteira. Seus programas estão prontos pra isso?*
  * **H1 (Aprovado p/ v2):** *Edite 30 programas CNC de uma vez — sem medo de errar.*
  * **Subheadline (Aprovado p/ v2):** *A mesma troca, em quantos arquivos você quiser, com visualização de cada alteração em tempo real antes de gravar.*
  * **CTA Primário:** *Baixar o FlowNC Beta (grátis)*
  * **Microtexto sob o CTA:** *Experimente a primeira versão de teste gratuita até 01/09/2026 · Sistema para Desktop Windows · Offline · Sem cartão*
  * **Alt da Imagem:** *Tela Edições em Lote do FlowNC com programas e chips de alteração*

---

## Bloco 2: Problema / Dor (Interesse)

* **Contexto Visual:** Seção clara com storytelling curto e 4 cards com ícones lineares (relógio, setas de repetição, balões de fala, ferramenta quebrada).
* **Textos:**
  * **Kicker:** *O gargalo não é a sua máquina — é o preparo dos programas.*
  * **H2:** *A rotina que trava o chão de fábrica*
  * **Storytelling:** *Toda fábrica conhece essa cena: a máquina tem magazine pra virar o turno sozinha, mas a fila de programas nunca está pronta. Preparar e conferir tudo no bloco de notas dá tanto trabalho — e tanto medo de deixar passar erro — que o operador empurra pra depois. Resultado: um equipamento de centenas de milhares de reais parado, esperando texto.*
  * **Card 1 (Fuso Parado):** *Máquina esperando programa — O magazine está montado, a máquina podia emendar um programa no outro a noite toda. Mas preparar a fila no bloco de notas dá tanto trabalho que ninguém monta — e o fuso fica parado.*
  * **Card 2 (Retrabalho):** *Retrabalho — O cliente mudou o inserto e agora são 30 programas pra corrigir. Um por um. A mesma edição, trinta vezes. Quando termina, o turno já acabou.*
  * **Card 3 (Babel):** *Torre de Babel — Fanuc fala uma língua, Siemens fala outra, Haas fala outra. Usar o código errado na máquina errada é receita pra alarme — ou pior.*
  * **Card 4 (Medo de Errar):** *Medo de errar — Um caractere trocado no código e a ferramenta quebra, a máquina para, a peça vai pro lixo. Esse medo trava o operador antes de cada envio.*
  * **CTA Secundário:** *Veja como resolver ↓ (âncora para #solucao)*

---

## Bloco 3: Solução (Desejo)

* **Contexto Visual:** 4 linhas de texto e imagem alternados, cada uma com badge de benefício, H3, parágrafo explicativo e caixa de destaque "Na prática:".
* **Textos:**
  * **Kicker:** *FlowNC: edite em lote, confira antes de gravar e publique com confiança — tudo em português.*
  * **H2:** *A fila do dia montada em minutos — não em uma tarde inteira.*
  * **Subtítulo:** *O FlowNC é o editor CNC moderno, em português, que transforma horas de preparo manual em minutos de trabalho conferido — do lote inteiro ao último caractere.*
  * **Pilar 1 (Edição em Lote):**
    * *H3:* Monte a alteração uma vez. Aplique na pasta inteira.
    * *Parágrafo:* Selecione os programas, configure a troca (substituir, inserir bloco, remover comando ou renomear) e veja exatamente o que vai mudar em cada arquivo — antes de gravar qualquer coisa. O que levava uma tarde, termina em minutos.
    * *Na Prática:* monte a troca (ex.: M08 → M07), selecione 30 programas e cada arquivo mostra o seu chip com o que será alterado — nada muda antes de você mandar.
  * **Pilar 2 (Conferência):**
    * *H3:* Conflitos aparecem antes. Resultados aparecem depois.
    * *Parágrafo:* Se um código não existe no programa ou se há conflito entre alterações, o FlowNC avisa com um badge âmbar antes de você executar. Depois, o relatório mostra exatamente o que foi aplicado em cada programa — linha por linha.
    * *Na Prática:* ao final, o relatório confirma "30 de 30 programas alterados", troca por troca, linha por linha — é a sua conferência documentada antes de mandar pra máquina.
  * **Pilar 3 (Editor):**
    * *H3:* Código colorido, clique interativo, desfazer — dentro do mesmo app.
    * *Parágrafo:* O editor destaca cada família de código por cor (G em azul, M em laranja, coordenadas em verde, comentários em cinza), com pesquisa rápida, ir para linha (Ctrl+G) e desfazer imediato após salvar. Tudo no mesmo ambiente, sem trocar de programa.
    * *Na Prática:* com cada família numa cor, um comando fora do lugar salta aos olhos na hora — antes de ir pra máquina, não depois do alarme.
  * **Pilar 4 (Biblioteca por Máquina):**
    * *H3:* Seus cabeçalhos, ciclos e sub-rotinas a um clique — organizados por máquina.
    * *Parágrafo:* Cada máquina da fábrica tem seu perfil no FlowNC, com biblioteca própria de códigos e snippets. Salvou uma vez, usa sempre. Troca de máquina no seletor do topo e o FlowNC carrega a biblioteca certa.
    * *Na Prática:* troque do torno para o centro no seletor do topo e a biblioteca certa carrega na hora — comando de Fanuc não vai parar no programa da Siemens.
  * **Faixa Roadmap:** *No roadmap: validação de códigos perigosos em tempo real · tradução automática entre dialetos de controladores. Quando estiver pronto, você será o primeiro a saber.*
  * **CTA da Seção:** *Baixar o FlowNC Beta (grátis)*

---

## Bloco 4: ROI / Economia (Desejo)

* **Contexto Visual:** Seção escura. Tabela comparativa "Manual × FlowNC", gráfico de barras de tempo e callout box de destaque do custo de máquina parada.
* **Textos:**
  * **Kicker:** *Faça a conta: 5 horas de edição manual viram minutos — e cada hora de fuso parado custa mais que meses de FlowNC.*
  * **H2:** *Mais horas de fuso girando, com a mesma equipe.*
  * **Subtítulo:** *Cenário real de uma fábrica com 30 programas para ajustar:*
  * **Tabela:**
    * *Tempo:* Na mão: ~10 min por programa × 30 = ~5 horas \| FlowNC: Montar a alteração + executar = minutos
    * *Custo do Operador:* Na mão: ~5h × R$20/h = ~R$100 por lote \| FlowNC: Fração do tempo
    * *Risco:* Na mão: Cada arquivo aberto é uma chance de erro \| FlowNC: Pré-visualização + aviso antes de gravar
  * **Disclaimer:** *(Valores médios de mercado — faça a conta com os seus.)*
  * **Callout / Card 1 (Hora-Máquina Parada):** *Hora-máquina parada — Uma hora de máquina parada custa entre R$150 e R$250 na maioria das fábricas brasileiras. Uma fresa de topo quebrada por código errado custa de R$150 a R$600. O FlowNC custa menos que um inserto.*
  * **Card 2 (Utilização):** *Utilização por turno — Sua máquina só dá lucro com o fuso girando. Programas prontos e conferidos em minutos significam a fila do dia montada cedo — e a máquina emendando um programa no outro, inclusive à noite. Cada hora a mais de fuso por dia é produção que você já estava pagando pra ter, mas não tinha.*
  * **CTA da Seção:** *Baixar o FlowNC Beta (grátis)*

---

## Bloco 5: Comparativo (Desejo)

* **Contexto Visual:** Tabela comparativa detalhada de recursos entre o FlowNC, editores gratuitos e editores tradicionais importados.
* **Textos:**
  * **Kicker:** *Por que não continuar no grátis? Porque grátis não edita em lote, não avisa conflito, não gera relatório e não fala português.*
  * **H2:** *FlowNC vs. o que você usa hoje*
  * **Colunas:** *Recurso \| FlowNC \| Grátis (Notepad++ / NC Viewer) \| Editores tradicionais (em inglês)*
  * **Linhas de Comparação:** Edição em lote (pasta inteira) · Pré-visualização antes de gravar · Avisos de conflito · Relatório do que mudou · Interface em português (PT-BR) · Suporte em português · Interface moderna (2026) · Perfis por máquina · Snippets editáveis por máquina · Preço em R$ (✓ grátis no beta / Grátis / US$250–575 dólar) · Funciona 100% offline · Pix na compra (pós-beta)
  * **Nota:** *(Comparação baseada em recursos publicados dos concorrentes em julho/2026.)*

---

## Bloco 6: Provas / Convite de Fundador (Desejo / Credibilidade)

* **Contexto Visual:** Seção sem depoimentos de clientes (por regras de honestidade, pois é produto novo). Foco no convite para participar do desenvolvimento do Beta como membro fundador.
* **Textos:**
  * **Kicker:** *Feito no Brasil, em português, por quem entende a rotina da usinagem.*
  * **H2:** *Seja um dos primeiros a testar*
  * **Storytelling:** *O FlowNC está em fase beta — e os primeiros testadores estão ajudando a moldar o produto. Se você trabalha com programação CNC no dia a dia, sua opinião vale mais do que qualquer pesquisa de mercado. Queremos saber: o que funciona, o que falta, o que atrapalha. Em troca, você recebe acesso antecipado e gratuito ao FlowNC completo — enquanto os outros ainda vão estar editando no bloco de notas.*
  * **Card 1 (Acesso Grátis):** *Acesso completo, grátis — Todos os recursos liberados até 01/09/2026. Sem versão capada, sem função escondida atrás de cadastro — o FlowNC inteiro, de graça, durante o beta.*
  * **Card 2 (Feedback):** *Você molda o produto — O que os primeiros testadores apontarem — o que funciona, o que falta, o que atrapalha — vira prioridade de desenvolvimento. Seu feedback vai direto pra quem faz o app.*
  * **Card 3 (Fundador):** *Condição de fundador — Quem participa do beta é avisado primeiro do lançamento oficial e garante condição especial de preço — antes de todo mundo. [FALTA: Mestre definir o valor/benefício real da condição de fundador].*
  * **CTA da Seção:** *Quero testar o FlowNC Beta*
  * **Selo:** *Feito no Brasil · Suporte em PT-BR · Dados 100% no seu PC*

---

## Bloco 7: FAQ (Quebra de Objeções)

* **Perguntas e Respostas:**
  1. *Funciona com a minha máquina?* Sim. Se lê G-code (Fanuc, Siemens, Haas, Mazak, Heidenhain…), serve. O editor manipula arquivo-texto padrão e perfis evitam misturar comandos.
  2. *Preciso de internet pra usar?* Não. O FlowNC funciona 100% offline, ideal para a realidade do chão de fábrica.
  3. *O pessoal de TI precisa liberar alguma coisa?* Não. O software é distribuído como executável portátil. Basta extrair o ZIP e rodar. Sem necessidade de privilégios de administrador.
  4. *O que acontece quando o beta acabar em 01/09/2026?* O app exibirá um aviso nos últimos 7 dias. Após o vencimento, mostrará uma tela com link para atualização ou compra. Seus arquivos locais e de configuração permanecem intactos.
  5. *Quanto vai custar depois do beta?* O preço será anunciado antes do fim do beta. O valor será cobrado em reais, via Pix/cartão e com nota fiscal brasileira, tendo como referência custar menos que uma fresa de topo. Testadores do beta terão uma condição especial de fundador.
  6. *Vai ter nota fiscal?* Sim. Emitiremos nota fiscal eletrônica brasileira (NF-e) na venda das licenças comerciais após o período beta.
  7. *Roda em qual Windows?* Windows 10 e 11 (arquitetura de 64 bits), sem exigência de hardware potente.
  8. *Funciona com pastas grandes, contendo centenas de programas?* Sim. O FlowNC foi projetado para lidar com grandes volumes de arquivos sem travamentos.
  9. *Vocês veem ou coletam meus programas CNC?* Não. O processamento é 100% local no seu computador. O único dado que coletamos é o e-mail cadastrado para avisos de novas versões.
  10. *Preciso saber programar computadores para usar o sistema?* Não. A interface é totalmente visual e em português, pensada especificamente para o modelo mental e vocabulário do operador e programador de usinagem.

---

## Bloco 8: Oferta Beta + Formulário (Ação)

* **Contexto Visual:** Caixa de formulário limpa para captura de leads e guia SmartScreen visual explicando passo a passo como realizar a instalação e vencer o bloqueio de segurança padrão do Windows.
* **Textos:**
  * **Kicker:** *Sem cartão, sem cadastro longo — só o e-mail pra te avisar das versões novas.*
  * **H2:** *Grátis durante o beta. Em troca, queremos seu feedback.*
  * **Subtítulo:** *O FlowNC Beta é gratuito até 01/09/2026. Não precisa de cartão, não precisa de cadastro longo — só um e-mail para avisarmos quando sair versão nova ou quando o lançamento oficial chegar. Seus arquivos ficam no seu PC. Nada sobe pra nuvem. Nada sai da sua máquina.*
  * **Formulário:**
    * *Campo 1:* E-mail * (seu@email.com)
    * *Campo 2 (Opcional):* Nome (Como podemos te chamar?)
    * *Botão:* Baixar o FlowNC Beta
    * *Microcopy:* Download direto em ZIP · Sem spam — só avisos de versão nova e do lançamento · Você sai da lista quando quiser.
    * *Erro:* Confira o endereço de e-mail e tente de novo.
    * *Sucesso:* Pronto! O download vai começar em instantes. Se não começar, clique aqui para baixar manualmente.
  * **Guia SmartScreen (3 Passos):**
    * *Título:* Primeira vez abrindo? O Windows pode mostrar avisos — é normal. Siga os 3 passos.
    * *Intro:* O FlowNC Beta ainda não tem assinatura digital paga (ela entra no lançamento oficial). Por isso o navegador e o Windows podem desconfiar do executável. O programa é seguro e roda offline:
    * *Passo 1:* No navegador: Se o Chrome/Edge segurar o download com "arquivo não é baixado com frequência", clique nos três pontinhos ao lado do download e selecione "Manter" (ou "Manter assim mesmo").
    * *Passo 2:* Extraia o ZIP (Não pule!): Clique com o botão direito no ZIP baixado -> "Extrair Tudo..." -> Escolha uma pasta. Não execute de dentro do ZIP, caso contrário ele não conseguirá gravar dados locais de configuração.
    * *Passo 3:* No Windows: Ao abrir o FlowNC.exe, clique em "Mais informações" no aviso azul e selecione "Executar assim mesmo". Apenas na primeira vez.

---

## Bloco 9: Fechamento & Rodapé (Ação / Consistência)

* **Textos:**
  * **Kicker:** *Volte pra produção. Deixe o retrabalho com o FlowNC.*
  * **H2:** *O gargalo não é a sua máquina. É o bloco de notas.*
  * **Subheadline:** *A fila de programas pronta e conferida em minutos — é isso que separa uma máquina parada de uma máquina rodando sem parar.*
  * **CTA Terminal:** *Baixar o FlowNC Beta (grátis)*
  * **Rodapé:** *v4.0 · Beta · contato.flownc@gmail.com · Joinville, SC — Brasil · Termos de Uso · Política de Privacidade · © 2026 Rafael Eleotério · Todos os direitos reservados.*
