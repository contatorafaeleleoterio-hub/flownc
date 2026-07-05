# Estudo de Anatomia e Proporções em Imagens de Usinagem CNC

Este estudo analisa a estrutura física, as escalas reais e as relações de proporção dos componentes de um Centro de Usinagem Vertical (VMC) e de um Torno CNC. Ele serve de base técnica para a elaboração de prompts de Inteligência Artificial e como guia de auditoria visual contra os erros e anomalias típicos de geradores de imagem.

---

## 1. O Fuso e a Conexão de Ferramentas (Spindle & Tooling)

O fuso (spindle) é o coração rotativo do Centro de Usinagem. Para retratá-lo com precisão macro, a Inteligência Artificial deve respeitar a montagem mecânica real:

```
+----------------------------------------------------+
|                CABEÇOTE DO FUSO                    |
|                (Spindle Head)                      |
+----------------------------------------------------+
|                 NARIZ DO FUSO                      |
|                (Spindle Nose)                      |
+---------+--------------------------------+---------+
          |  FLANGE DO PORTA-FERRAMENTAS   |
          |  (BT40/ISO40 Flange - Ø63mm)   |
          +--------------------------------+
          |         PINÇA / MANDRIL        |
          |         (ER32 - Ø50mm)         |
          +--------------------------------+
          |     HASTE DA FRESA (Shank)     |
          |     ======================     |
          |     CANAIS CORTANTES (Flutes)  |
          |     ~~~~~~~~~~~~~~~~~~~~~~     |
          +--------------------------------+
```

### Proporções e Escalas Reais
*   **Diâmetro do Nariz do Fuso:** Normalmente varia de **70 mm a 100 mm**. É uma peça cilíndrica de aço maciço e brilhante.
*   **Cone Porta-Ferramentas (BT40/ISO40):** O cone cônico de encaixe fica **totalmente inserido** e oculto dentro do fuso. O que fica exposto é a flange circular do porta-ferramentas, que tem um diâmetro padronizado de **63 mm** e espessura de aproximadamente **15 mm**. Essa flange possui duas ranhuras laterais simétricas para os blocos de arraste.
*   **Porca da Pinça (ER32 Collet Nut):** O mandril de pinça prolonga-se abaixo da flange. A porca de aperto ER32 possui diâmetro externo de **50 mm** e rasgos para chave de aperto.
*   **Fresa de Topo (End Mill):** A fresa de metal duro (geralmente cinza-grafite fosco ou com coberturas douradas/bronzeadas de TiN ou AlTiN) tem diâmetros realistas entre **6 mm e 16 mm**.
    *   **Proporção de Escala:** O diâmetro do fuso (100 mm) é aproximadamente **6 a 10 vezes maior** que o diâmetro da fresa de corte (10 mm).
    *   **Proporção de Comprimento (Stick-out):** A fresa não deve se projetar demasiadamente. O comprimento exposto da ponta cortante até a porca da pinça deve ser curto (geralmente **30 mm a 60 mm**) para garantir a rigidez contra a flexão. Uma fresa excessivamente longa pareceria uma broca desproporcional e indicaria falta de rigidez mecânica.

### Erros Comuns de IA para Evitar:
1.  **Ferramenta Flutuante ou Colada:** O fuso não pode se fundir diretamente com os canais da fresa sem a presença da flange do porta-ferramentas e da porca de pinça intermediária.
2.  **O Cone BT40 Exposto:** Gerar o cone cônico retificado visível fora da máquina enquanto esta realiza o corte. O cone deve estar embutido no fuso.
3.  **Proporções Invertidas:** Fresa de topo com o mesmo diâmetro do nariz do fuso, fazendo a ferramenta parecer um cilindro maciço gigante que a máquina não teria torque para girar.

---

## 2. O Sistema de Refrigeração e Óleo Solúvel (Coolant System)

A refrigeração serve para lubrificar, resfriar e remover cavacos do ponto de corte.

*   **Dispositivos de Injeção:**
    *   **Anel de Refrigeração:** Pequenos bicos metálicos rosqueados diretamente ao redor da face do fuso.
    *   **Mangueiras Articuladas (Loc-Line):** Tubulações segmentadas de plástico azul e bicos cônicos laranjas. Elas são montadas no cabeçote estático da máquina, nunca na parte giratória do fuso.
*   **Direcionamento Físico:** Os bicos das mangueiras devem apontar exatamente para o ponto onde a ponta da fresa toca o bloco de metal, e não para o fuso, porta-ferramentas ou para o ar.
*   **Aspecto do Fluido:** O óleo solúvel misturado com água forma uma emulsão de aspecto **branco-leitoso espesso** ou **azul/verde translúcido**. Ele jorra em fluxo concentrado.
*   **Estado Estático (Pausa):** Para imagens estáticas de close-up (como a transição `bg-transicao-spindle` solicitada), a refrigeração deve ser mostrada desligada, com gotículas densas de fluido acumuladas na pinça e escorrendo gravitacionalmente pela haste da fresa, acumulando-se na ponta.

### Erros Comuns de IA para Evitar:
1.  **Jatos Sem Origem:** Fluido caindo do teto da cabine como chuva ou brotando do próprio corpo giratório do fuso.
2.  **Mangueiras Enroscadas:** Mangueiras de refrigeração representadas como mangueiras de jardim moles ou cabos elétricos soltos enrolados no fuso em movimento (o que causaria colisão mecânica imediata).
3.  **Falta de Direcionamento:** Bicos apontados para direções aleatórias sem conexão com o ponto de usinagem.

---

## 3. Os Cavacos de Metal (Metal Chips)

Os cavacos são os detritos cortados da peça e dizem muito sobre a operação.

*   **Cavacos de Aço:** Longos, em espirais helicoidais contínuas (como molas). Podem apresentar cor cinza-metálica prateada ou tons azulados/castanhos devido ao calor extremo gerado na zona de cisalhamento que oxida o aço ao entrar em contato com o ar.
*   **Cavacos de Alumínio:** Pequenos, curtos, planos, em formato de lascas prateadas brilhantes ou pequenas "vírgulas". Não mudam de cor com o calor.
*   **Acúmulo Realista:** Os cavacos acumulam-se nas ranhuras em T da mesa da máquina, sobre os mordentes da morsa de fixação e no fundo da carenagem de proteção. Eles grudam em superfícies metálicas devido à presença viscosa do óleo solúvel.

### Erros Comuns de IA para Evitar:
1.  **Cavacos Flutuantes:** Cavacos perfeitamente suspensos no ar sem movimento ou borrado de velocidade.
2.  **Geometrias de Parafusos:** A IA frequentemente gera cavacos que parecem parafusos reais, arruelas ou pedaços de plástico derretido em vez de tiras de metal cortadas.
3.  **Fagulhas de Fresamento:** Fresas de metal duro gerando chuvas de fagulhas em alumínio ou aço. Na usinagem lubrificada, **não há fagulhas**, apenas cavacos e vapor sutil.

---

## 4. Mesa de Usinagem, Fixação e Geometria da Peça

*   **Mesa Ranhurada em T:** A mesa do VMC é de ferro fundido cinza-escuro com ranhuras em T usinadas paralelas, usadas para alinhar e fixar morsas ou grampos.
*   **Morsa de Precisão:** Morsa robusta de aço retificado com mordentes paralelos segurando a peça. Geralmente há marcas de batidas de martelo de borracha ou ranhuras leves de uso.
*   **Fixação Plausível:** A peça deve estar presa horizontalmente entre os mordentes da morsa. A fresa ataca a peça verticalmente. Não deve haver grampos ou morsas flutuando ou presos em posições geometricamente impossíveis.

---

## 5. Morsa de Precisão CNC (Milling Vise) e Alinhamento

A morsa de precisão é o método de fixação mais comum no chão de fábrica. Ela possui regras estritas de geometria e cores:

*   **Cor Padrão Comercial:** O corpo de ferro fundido nodular da morsa de precisão (especialmente no mercado brasileiro) é tradicionalmente pintado na cor **azul industrial** (azul escuro ou azul royal médio). 
*   **Superfícies Retificadas:** As superfícies funcionais da morsa **não são pintadas** e devem ser representadas como aço retificado brilhante e polido:
    *   As guias prismáticas retas por onde desliza o mordente móvel.
    *   A face interna e o topo dos mordentes (jaws).
*   **Mordentes e Placas (Jaw Plates):** A morsa possui um mordente fixo na parte traseira e um móvel na dianteira. Placas de aço temperado retificado são parafusadas na face interna dos mordentes por parafusos sextavados embutidos pretos. A peça (um bloco retangular de metal) fica espremida entre as duas placas.
*   **Fuso de Aperto:** Na parte frontal da morsa, há uma ponta sextavada de aço exposta onde o operador conecta a manivela ou chave de aperto.
*   **Alinhamento na Mesa (Física Geométrica):**
    *   A mesa da máquina CNC possui ranhuras em T paralelas que correm na horizontal (eixo X, da esquerda para a direita, ao olhar de frente).
    *   **Orientação da Morsa:** A morsa é montada perpendicularmente a essas ranhuras, ou seja, alinhada ao eixo Y (90 graus em relação aos rasgos horizontais, estendendo-se em profundidade para o fundo da máquina).
    *   **Fixação:** A morsa é presa nas ranhuras horizontais em T por meio de parafusos prisioneiros de alta resistência com porcas sextavadas pretas e arruelas grossas, ou garras de fixação laterais (clamps). Estes fixam as abas da base da morsa às ranhuras T da mesa.

---

## 6. Diretrizes de Prompt Antianomalia para Usinagem (Antipadrões de Prompt)

Ao escrever prompts em inglês para modelos de geração de imagens (como o Nano Banana), adicione as seguintes cláusulas negativas e positivas estruturadas para blindar o modelo contra erros comuns:

| O que exigir (Positive Constraints) | O que proibir (Negative Constraints) |
| :--- | :--- |
| `precise scale and proportions between spindle and tool` | `no oversized tools, no giant drills, no giant end mills` |
| `BT40 tool holder with symmetrical flange and ER32 collet chuck` | `no exposed bare tapered shanks outside the spindle` |
| `blue industrial precision milling vise clamped to the T-slot table` | `no floating parts, no floating clamps, no impossible geometry` |
| `the vise is aligned perpendicular to the horizontal table slots` | `no misaligned vises, no diagonal mounting unless specified` |
| `metal block workpiece securely clamped between hardened steel jaws` | `no floating workpieces, no workpiece holding without a clamp` |
| `spiral steel chips and metallic debris resting on the table` | `no floating chips, no debris shaped like screws or bolts` |
| `droplets of milky-white coolant dripping from the tool tip` | `no biological-like hoses, no tangled wires near rotating parts` |
| `industrial blue-gray shadows, cold LED light` | `no sci-fi holograms, no glowing lasers, no sparks in milling` |
| `clean industrial photo, gritty workshop floor with subtle oil stains` | `no polished clean-room laboratory, no futuristic workspace` |
