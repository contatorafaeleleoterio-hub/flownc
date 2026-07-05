# Requisitos Técnicos do Setor (Usinagem CNC)

Este documento serve de gabarito para a geração e revisão de imagens de marketing do FlowNC. O público-alvo (programadores, operadores e proprietários de fábricas de usinagem) possui olho clínico extremamente apurado; erros de física, ferramentas incorretas ou configurações impossíveis quebram a credibilidade imediatamente.

---

## 1. Anatomia Obrigatória das Máquinas

### Centro de Usinagem Vertical (VMC)
* **Carenagem Fechada:** Toda a área de corte deve ser envolta por uma carenagem metálica com janelas de policarbonato com marcas sutis de uso/respingos.
* **Porta de Correr:** Abertura frontal em trilho metálico. Durante a usinagem, a porta deve estar fechada. Pode ser mostrada aberta apenas se o ciclo estiver explicitamente concluído e o fuso estiver totalmente parado.
* **Painel de Comando Pendente (CNC Controller):** Localizado sempre à direita da janela da máquina. 
  * Deve conter uma tela industrial com código G (linhas de texto como `G01 X120.5 Y-80.0`).
  * Teclado físico industrial de membrana com botões de controle de eixos.
  * Botão de parada de emergência cogumelo vermelho sobre base amarela em destaque.
  * Seletores rotativos físicos (knobs) para avanço (Feedrate) e rotação (Spindle override).
* **Magazine de Ferramentas (Tool Changer):** Carrossel ou braço trocador contendo cones porta-ferramentas (BT40/ISO40) com diferentes fresas/brocas organizadas.
* **Mesa e Fixação (Morsa de Precisão):** Mesa de ferro fundido com ranhuras em T paralelas dispostas na horizontal. A peça deve estar presa em uma morsa de precisão industrial pintada na cor **azul industrial** com guias e mordentes retificados em aço brilhante. A morsa é obrigatoriamente montada perpendicular aos rasgos horizontais da mesa (alinhada no eixo Y, estendendo-se para trás). A fixação à mesa ocorre por meio de parafusos com porcas T sextavadas pretas.
* **Sistema de Refrigeração:** Mangueiras flexíveis (geralmente tubulações azuis e laranjas articuladas) apontadas diretamente para a ponta da ferramenta.
* **Cavacos Reais:** Presença de cavacos metálicos de aço (azulados ou prateados, em formato espiralado longo) ou de alumínio (prateados, curtos e brilhantes) acumulados na base da mesa e ao redor da peça.

### Torno CNC
* **Placa de Castanhas:** Placa de fixação de 3 castanhas segurando uma peça cilíndrica de metal.
* **Torre Porta-Ferramentas:** Torre indexadora poligonal (geralmente de 8 a 12 posições) com suportes de ferramentas de torneamento de placa de metal dura (pastilhas intercambiáveis) apontadas para a peça.
* **Contraponto:** Corpo oposto alinhado ao centro da placa para apoiar peças longas (quando aplicável).
* **Porta Fechada:** Porta de correr fechada durante todo o ciclo de corte.

---

## 2. Física e Coerência Operacional

* **Refrigeração em Contato:** O óleo solúvel (líquido jorrando na cor branco-leitosa ou translúcida) só deve fluir abundantemente se a ferramenta estiver encostada e cortando a peça. Se a ferramenta estiver parada ou distante, a refrigeração deve estar desligada ou apenas gotejando.
* **Fagulhas e Usinagem:** **Usinagem de alumínio e aço doce NÃO produz fagulhas.** Fagulhas vermelhas/amarelas só ocorrem em processos de retífica, corte por atrito extremo ou ligas exóticas específicas. Fresamento padrão de desbaste ou acabamento gera apenas cavacos voando, nunca fagulhas estilo esmeril.
* **Coerência da Ferramenta:** 
  * Fresa de topo (end mill) plana, esférica ou toroidal para operações no Centro de Usinagem Vertical.
  * Pastilhas de metal duro (quadradas, triangulares, rômbicas) presas em suportes de torneamento para o Torno CNC.
* **Segurança no Trabalho:** Nunca exibir mãos de operadores dentro do envelope de trabalho da máquina enquanto ela estiver em movimento. Mãos só podem aparecer ajustando uma peça parada com a porta aberta e o painel desligado.

---

## 3. Ambiente de Chão de Fábrica Brasileiro

* **Piso Industrial Real:** Piso de concreto cinza ou revestimento epóxi cinza/azul com marcas sutis de uso, riscos de movimentação de paletes e marcas discretas de óleo. Sem sujeira excessiva, mas sem esterilidade futurista.
* **Iluminação Fria:** Luzes LED industriais ou lâmpadas fluorescentes tubulares pendentes gerando iluminação fria e direta sobre as máquinas, com sombras marcadas no chão.
* **Apoio Técnico:** Bancadas de aço azul ou cinza com ferramentas manuais (paquímetros, chaves Allen, micrômetros) e panos de limpeza.
* **Etiquetas e Sinalização:** Placas e avisos de segurança em português do Brasil ("Use EPI", "Cuidado: Alta Tensão", "Apenas Pessoal Autorizado"). Tomadas blindadas industriais trifásicas vermelhas/azuis (380V / 220V) fixadas em colunas de concreto.

---

## 4. Proibições Absolutas

* **Estética Sci-Fi e Futurista:** Proibido braços robóticos flutuantes, hologramas azuis projetados no espaço, painéis inteiramente touch holográficos ou ambientes estéreis de laboratório espacial.
* **Máquinas sem Proteção (Sem Carenagem):** Nenhuma usinagem de metal deve ocorrer com a máquina aberta sem carenagem de proteção.
* **Modelos de Banco de Imagens Cliché:** Operários sorridentes, limpos demais, olhando para a câmera com óculos de segurança impecáveis e capacetes brancos reluzentes dentro de uma oficina limpa como consultório médico. A estética deve focar no maquinário robusto e no realismo técnico.
* **Texto e Logos de Marcas Reais:** Nomes legíveis de fabricantes de máquinas como DMG MORI, Romi, Haas, Mazak ou Fanuc devem ser evitados para não causar problemas de copyright. Textos gerados por IA aleatórios e ilegíveis devem ser limpos ou eliminados.
* **Geometrias Impossíveis:** A fresa não pode estar cortando o ar enquanto cavacos saem dela, nem atravessar uma morsa de fixação, nem flutuar em posições fisicamente incorretas.

---

## 5. Relações de Escala e Proporção Visual

Para mitigar as anomalias comuns de Inteligência Artificial que geram ferramentas gigantescas (fora de escala), cabos pendentes irrealistas ou conexões absurdas, aplique as seguintes proporções:
*   **Proporção de Diâmetro:** O diâmetro do nariz do fuso deve ser aproximadamente **6 a 10 vezes maior** que o diâmetro da haste/ponta da fresa.
*   **Proporção de Stick-out (Comprimento):** O comprimento da fresa projetado para fora do mandril/pinça deve ser curto (representando cerca de **30 mm a 60 mm** em escala real, ou metade do comprimento exposto da pinça).
*   **Intermediação do Mandril:** A ferramenta nunca se conecta diretamente ao fuso giratório. Deve existir visualmente a flange do porta-ferramenta (BT40/ISO40) e a porca de pinça (ER32) intermediando a montagem.
*   *Estudo complementar detalhado:* Veja mais em [ESTUDO-ANATOMIA-MAQUINAS.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/ESTUDO-ANATOMIA-MAQUINAS.md).

---

## 6. Checklist de Revisão (Sim/Não)

O Revisor deve validar cada imagem contra os seguintes 20 critérios:

1. [ ] A máquina retratada possui carenagem física e vidro de proteção? (Sim/Não)
2. [ ] O painel de comando está localizado corretamente à direita? (Sim/Não)
3. [ ] A peça metálica está presa de forma plausível por morsa ou placa? (Sim/Não)
4. [ ] A refrigeração líquida (se ativa) está direcionada ao ponto exato de corte? (Sim/Não)
5. [ ] Há ausência de fagulhas em usinagem convencional de fresamento/torneamento? (Sim/Não)
6. [ ] A ferramenta de corte mostrada condiz com o maquinário (fresa para VMC / pastilha para Torno)? (Sim/Não)
7. [ ] Os cavacos no fundo têm formato realista (espiralados de aço ou curtos de alumínio)? (Sim/Não)
8. [ ] O piso industrial e o galpão transmitem marcas de uso reais (estética de chão de fábrica)? (Sim/Não)
9. [ ] A iluminação do galpão é fria e industrial (sem tons neon extravagantes)? (Sim/Não)
10. [ ] Há ausência de elementos de ficção científica (hologramas, robôs futuristas)? (Sim/Não)
11. [ ] Não há operários posando com estética limpa artificial de banco de imagens? (Sim/Não)
12. [ ] Não há textos ilegíveis, caracteres gerados deformados ou marcas reais legíveis? (Sim/Não)
13. [ ] A física das peças e sombras é consistente com o ambiente? (Sim/Não)
14. [ ] A imagem respeita a proporção de aspecto (ex: 21:9 para fundos / 1:1 para criativos)? (Sim/Não)
15. [ ] A paleta de cores predominante respeita os tons da marca (azul-escuro e cinzas no fundo)? (Sim/Não)
16. [ ] A fresa de topo está em escala realista em relação ao diâmetro do fuso (fuso ~10x mais largo que a fresa)? (Sim/Não)
17. [ ] O comprimento exposto da fresa (stick-out) é curto e plausível, sem parecer uma broca gigante? (Sim/Não)
18. [ ] A ferramenta está presa por um mandril de pinça/porta-ferramentas real, sem se fundir diretamente ao fuso? (Sim/Não)
19. [ ] A morsa de fixação possui cor azul industrial com guias e mordentes retificados brilhantes? (Sim/Não)
20. [ ] A morsa de fixação está montada de forma perpendicular (90 graus) em relação às ranhuras horizontais em T da mesa? (Sim/Não)
