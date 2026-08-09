# Detalhamento de Utilitários CNC - FlowNC

Este documento especifica a implementação das calculadoras e utilitários satélites do projeto FlowNC. O objetivo é detalhar o comportamento, as fórmulas, as necessidades de interface e a prioridade de cada um.

# Grupo 1 — Calculadoras de corte (itens 1, 13, 14)

## 1. Calculadora de corte (feeds & speeds)

*   **O que faz:** Calcula a rotação ideal da máquina (RPM) e a velocidade com que a mesa/ferramenta deve se mover (Avanço em mm/min) para usinar uma peça sem quebrar a ferramenta, com base nas recomendações do fabricante da pastilha ou fresa.
*   **Como funciona / fórmulas:**
    *   **Rotação ($n$):** $n = \frac{v_c \times 1000}{\pi \times D_c}$ (em RPM)
    *   **Avanço da mesa ($v_f$):** $v_f = f_z \times z_n \times n$ (em mm/min) para fresamento. No torneamento, usa-se o avanço por rotação $f_n$ (mm/rev).
    *   **Entradas:** Velocidade de corte ($v_c$ em m/min), Diâmetro da ferramenta ($D_c$ em mm), Avanço por dente ($f_z$ em mm/dente), Número de facas/dentes ($z_n$).
    *   **Saídas:** $n$ (RPM) e $v_f$ (mm/min).
    *   **Faixas válidas:** $D_c > 0$, $z_n \ge 1$.
*   **Como implementar:**
    *   **Entradas do usuário:** Formulário simples de 4 campos. Selector para alternar o modo entre Fresamento (pede $f_z$ e facas) e Torneamento (pede apenas $f_n$).
    *   **Validações:** Impedir divisões por zero ou valores negativos.
    *   **Casos de borda:** Se a RPM calculada passar do giro máximo comum (ex: > 10.000 RPM), exibir um pequeno ícone de aviso de [validar] limite da máquina.
    *   **Dependências:** Nenhuma (standalone).
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** PySide6. Duas colunas: esquerda com os inputs (QDoubleSpinBox) e direita com grandes displays numéricos (Labels) para RPM e Avanço.
    *   **Atualização:** Cálculo em tempo real (evento `valueChanged`).
    *   **Estados de erro:** Campos com contorno avermelhado se deixados zerados.
*   **Fluxo de uso:**
    1. O usuário seleciona a aba "Avanços e RPM".
    2. Digita os dados do catálogo da ferramenta.
    3. O app exibe instantaneamente o resultado na tela direita.
*   **Prioridade:** Alta. Alta demanda no mercado de usinagem, excelente isca Grátis (Free) para atrair leads.

## 13. Calculadora de potência e força de corte

*   **O que faz:** Estima a força física que a ferramenta fará contra o material e a potência que o motor do eixo (spindle) vai gastar, ajudando o operador a saber se a máquina aguenta o passe sem desarmar ou vibrar.
*   **Como funciona / fórmulas:**
    *   **Potência de Corte no Fresamento ($P_c$):** $P_c = \frac{a_p \times a_e \times v_f \times k_c}{60 \times 10^6 \times \eta}$ (em kW)
    *   **Força de Corte ($F_c$):** $F_c = a_p \times f_n \times k_c$ (em N, torneamento simplificado).
    *   **Entradas:** Profundidade de corte ($a_p$ em mm), Largura/engajamento ($a_e$ em mm), Avanço ($v_f$ em mm/min), Eficiência da máquina ($\eta$, padrão 0.8 a 0.9).
    *   **Variável oculta:** Força específica de corte ($k_c$ em N/mm²).
    *   **Saídas:** Potência exigida (kW e HP), Força de corte (N).
*   **Como implementar:**
    *   **Entradas do usuário:** $a_p$, $a_e$, $v_f$, e um combobox para selecionar o "Material da Peça" (Aço 1020, Inox 304, Alumínio, etc).
    *   **Validações:** Valores zerados ou negativos.
    *   **Dependências:** Tabela interna em JSON contendo valores médios de $k_c$ [validar norma ISO 513 para grupos de material P, M, K, N, S, H].
    *   **Esforço:** Médio (exige estruturação do banco de materiais).
*   **Design de interação:**
    *   **Layout:** QComboBox para o material na parte superior. Sliders e QDoubleSpinBox combinados para a dimensão do corte.
    *   **Visualização:** Um "gauge" circular ou barra de progresso (verde a vermelho) mostrando a estimativa da exigência, como um tacômetro.
*   **Fluxo de uso:**
    1. Escolhe o material no dropdown.
    2. Insere profundidade, avanço e largura.
    3. Visualiza a potência em kW/HP estimada.
*   **Prioridade:** Média/Baixa demanda orgânica, mas forte recurso para Feature Pro, aumentando o valor percebido do software.

## 14. Calculadora de acabamento superficial (Ra)

*   **O que faz:** Diz o quão lisa ou áspera uma peça torneada vai ficar (rugosidade Ra) a partir do formato da ponta da ferramenta e da velocidade com que ela avança.
*   **Como funciona / fórmulas:**
    *   **Rugosidade média aritmética teórica ($R_a$):** $R_a \approx \frac{f_n^2}{32 \times r_\epsilon} \times 1000$ (em $\mu$m).
    *   **Entradas:** Avanço por rotação ($f_n$ em mm/rev), Raio de ponta da pastilha ($r_\epsilon$ em mm).
    *   **Saídas:** Acabamento teórico $R_a$ em $\mu$m.
*   **Como implementar:**
    *   **Entradas do usuário:** Apenas 2 campos - $f_n$ e $r_\epsilon$. Um campo de $R_a$ exigido.
    *   **Validações:** Impedir $r_\epsilon \le 0$ para evitar divisão por zero (Erro crítico).
    *   **Casos de borda:** Aviso de que pastilhas "wiper" (alisadoras) não seguem essa fórmula clássica. O resultado é "teórico ideal", na prática vibrações pioram o valor.
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** Interface bidirecional. O usuário pode colocar o $f_n$ e o raio para descobrir o $R_a$, OU preencher o $R_a$ que está no desenho e o raio que ele tem na máquina, para que o software calcule o Avanço Máximo permitido ($f_n \approx \sqrt{\frac{R_a \times 32 \times r_\epsilon}{1000}}$).
    *   **Estilo:** Limpo, minimalista. Incluir um diagrama esquemático simples (svg/png) do raio da ferramenta contra a peça.
*   **Fluxo de uso:**
    1. Operador checa no desenho técnico a tolerância de acabamento exigida (ex: $R_a$ 1.6).
    2. Entra com a ferramenta disponível (ex: raio 0.4mm).
    3. O sistema responde com o avanço máximo seguro (ex: 0.14 mm/rev).
*   **Prioridade:** Alta para operadores de torno. Excelente isca Grátis.

**Fontes do Grupo 1:**
- Fórmulas de usinagem e força específica de corte ($k_c$): Catálogo e Guias Técnicos Sandvik Coromant (Milling e Turning Formulas).
- Fórmulas de acabamento teórico ($R_a$): Norma de torneamento ISO, fórmulas de rugosidade teórica Sandvik Coromant.

---

# Grupo 2 — Geometria e trigonometria (itens 3, 10, 11, 18, 21)

## 3. Calculadora de trigonometria de oficina

*   **O que faz:** Resolve medidas desconhecidas de um triângulo. O operador entra com as medidas que o desenho da peça fornece, e o app devolve todos os outros lados e ângulos que faltam para o cálculo das coordenadas CNC.
*   **Como funciona / fórmulas:**
    *   **Matemática:** Trigonometria básica (SOH CAH TOA) e Lei dos Senos/Cossenos para triângulos retângulos ou oblíquos.
    *   **Fórmulas:** $\sin(\theta) = \frac{Oposto}{Hipotenusa}$, $a^2 = b^2 + c^2 - 2bc \cos(A)$, $\frac{a}{\sin(A)} = \frac{b}{\sin(B)}$.
    *   **Entradas:** Lados ($a, b, c$) e Ângulos ($A, B, C$). O usuário deve fornecer no mínimo 3 valores (incluindo pelo menos um lado).
    *   **Saídas:** Os comprimentos e ângulos restantes e a área.
*   **Como implementar:**
    *   **Entradas do usuário:** 6 campos (3 para lados, 3 para ângulos).
    *   **Validações:** A soma dos ângulos deve ser $\le 180^\circ$. Impedir cálculos se os dados não formarem um triângulo real (ex: lado maior que a soma dos outros dois).
    *   **Esforço:** Baixo. A lógica é pura matemática, mas requer algumas tratativas condicionais baseadas nos dados preenchidos.
*   **Design de interação:**
    *   **Layout:** No centro, um diagrama simples e genérico de um triângulo com campos de entrada interativos localizados nas arestas (lados) e vértices (ângulos).
    *   **Estados de erro:** Alerta vermelho abaixo do diagrama: "Dados inconsistentes para formar um triângulo".
*   **Fluxo de uso:**
    1. O torneiro tem um eixo com um chanfro angulado, mas falta a cota final de Z.
    2. Ele digita o ângulo conhecido (ex: 30°) e o cateto oposto (X do chanfro).
    3. O app calcula o cateto adjacente (que será o Z na máquina).
*   **Prioridade:** Alta demanda no chão de fábrica. Ferramenta coringa e isca Grátis perfeita para SEO/Acessos.

## 10. Calculadora de cone / taper

*   **O que faz:** Calcula os parâmetros faltantes de um perfil cônico (como o diâmetro maior, menor, comprimento ou ângulo), livrando o torneiro da necessidade de fazer contas em rascunhos.
*   **Como funciona / fórmulas:**
    *   **Razão de Conicidade:** $k = \frac{D - d}{L}$
    *   **Ângulo da inclinação (Meio-ângulo, útil para o eixo X do torno):** $\tan\left(\frac{\alpha}{2}\right) = \frac{D - d}{2 \times L}$
    *   **Entradas:** Diâmetro Maior ($D$), Diâmetro Menor ($d$), Comprimento ao longo do eixo ($L$), Ângulo do cone ($\alpha$).
    *   **Saídas:** A variável ou as variáveis não preenchidas.
*   **Como implementar:**
    *   **Entradas do usuário:** Formulário numérico com $D$, $d$, $L$ e $\alpha$. Se o usuário preencher 3 dos 4, o aplicativo resolve o 4º.
    *   **Validações:** $D > d$ e Comprimento $L > 0$.
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** Ilustração visual de uma peça cônica em um torno (ou vista 2D cortada), com QDoubleSpinBox sobre as setas indicativas de dimensão.
*   **Fluxo de uso:**
    1. Operador preenche o Diâmetro Maior (20mm), Menor (15mm) e o ângulo fornecido no desenho (10°).
    2. O app preenche automaticamente o Comprimento necessário para alcançar essa geometria.
*   **Prioridade:** Média.

## 11. Calculadora de círculo de furos (bolt circle)

*   **O que faz:** Gera todas as coordenadas X e Y exatas para furação de múltiplos furos dispostos radialmente, pronto para copiar para o código da fresadora.
*   **Como funciona / fórmulas:**
    *   **Ângulo de incremento:** $\Delta\theta = \frac{360^\circ}{N}$
    *   **Coordenadas Cartesianas:** $X_i = X_c + \left(\frac{D}{2}\right) \times \cos(\theta_0 + i \times \Delta\theta)$ e $Y_i = Y_c + \left(\frac{D}{2}\right) \times \sin(\theta_0 + i \times \Delta\theta)$.
    *   **Entradas:** Centro X ($X_c$), Centro Y ($Y_c$), Diâmetro da circunferência ($D$), Número de furos ($N$), Ângulo do primeiro furo ($\theta_0$).
    *   **Saídas:** Lista de posições $X_i, Y_i$ de $i=0$ a $N-1$.
*   **Como implementar:**
    *   **Entradas do usuário:** 5 campos numéricos.
    *   **Validações:** $N \ge 2$, Diâmetro $> 0$.
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** Lado esquerdo com inputs. Lado direito com um preview visual de um flange circular mostrando a posição dos furos gerados (usar um mini QGraphicsView ou equivalente simples). Abaixo do preview, um bloco de texto com G-code (`X10.00 Y15.00`) e um botão "Copiar".
*   **Fluxo de uso:**
    1. Preenche os dados de um flange com 6 furos.
    2. Clica no botão "Copiar Coordenadas".
    3. Cola direto no arquivo sendo editado no FlowNC.
*   **Prioridade:** Alta. Funcionalidade clássica, utilidade diária para centro de usinagem e alta sinergia com o editor principal.

## 18. Calculadora de chanfro / interpolação

*   **O que faz:** Define o deslocamento correto em Z para fazer chanfros, compensando o fato de que a ponta da ferramenta chanfradora (chamfer mill) geralmente não é perfeitamente afiada (possui um "tip flat" / bico achatado).
*   **Como funciona / fórmulas:**
    *   **Deslocamento Nominal:** $Z_{nominal} = \frac{\text{Largura}}{\tan(\theta)}$ (onde $\theta$ é o ângulo da ferramenta).
    *   **Ajuste da ponta chata:** Para compensar a perda do bico, ajusta-se a profundidade para o centro efetivo do corte da ferramenta.
    *   **Entradas:** Largura do chanfro (mm), Ângulo do chanfro, Diâmetro da ponta chata (flat tip).
    *   **Saídas:** Coordenada de descida no eixo Z ($Z_{offset}$).
*   **Como implementar:**
    *   **Entradas do usuário:** Tamanho do chanfro desejado, Geometria da ferramenta.
    *   **Validações:** Impedir chanfros maiores que o tamanho nominal de corte da ferramenta inteira.
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** Esquema visual de zoom na quina da peça, mostrando a ferramenta penetrando no material e destacando onde seria a "ponta teórica" vs a "ponta real".
*   **Fluxo de uso:**
    1. Operador digita chanfro de 2x45°.
    2. Informa que o diâmetro da ponta da ferramenta é 1.5mm.
    3. A calculadora mostra a profundidade Z segura para não ferir a lateral da peça.
*   **Prioridade:** Média/Alta (salva material de sucata e evita erro de interpretação no centro de usinagem).

## 21. Calculadora de interpolação helicoidal / rosca fresada

*   **O que faz:** Corrige o avanço programado da máquina para operações de fresamento dentro de furos. Como a ferramenta gira em torno de si mesma e translada no raio, o avanço interno é dramaticamente diferente do avanço nominal, prevenindo quebra de fresas.
*   **Como funciona / fórmulas:**
    *   **Avanço Compensado no Centro ($F_{prog}$):** $F_{prog} = F_{borda} \times \left( \frac{D_{furo} - D_{fresa}}{D_{furo}} \right)$
    *   **Entradas:** Avanço desejado nos dentes ($F_{borda}$, extraído de catálogos), Diâmetro Maior da rosca interna/furo ($D_{furo}$), Diâmetro externo da fresa ($D_{fresa}$).
    *   **Saídas:** O valor "F" ajustado a ser escrito no G-code.
    *   **Fonte:** Documentação técnica de Thread Milling (Sandvik Coromant / Harvey Performance).
*   **Como implementar:**
    *   **Entradas do usuário:** 3 campos. $D_{furo}$, $D_{fresa}$ e $F_{borda}$ (mm/min).
    *   **Validações:** $D_{fresa}$ não pode ser maior ou igual a $D_{furo}$ (impossível fisicamente entrar no furo).
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** Minimalista, campo de destaque colorido para o "Avanço G-code Resultante".
    *   **Erros:** "Fresa maior que o furo".
*   **Fluxo de uso:**
    1. Operador checa no catálogo que o avanço periférico deve ser 300 mm/min.
    2. Coloca os diâmetros na calculadora (ex: furo 20mm, fresa 10mm).
    3. A calculadora diz: "G-code: F150. (Metade da velocidade para manter a mesma carga de cavaco no corte interno)".
*   **Prioridade:** Média (Muito nichado, mas quem faz rosca fresada tem extrema necessidade; grande percepção de valor "Pro").

**Fontes do Grupo 2:**
- Fórmulas de Thread Milling (Avanço Compensado): Diretrizes de Fresamento de Rosca da Sandvik Coromant e Harvey Performance Guides.
- Geometria e Bolt Circle: Fundamentos da matemática de oficina e referências de programação ISO e CNC-Cookbook.

---

# Grupo 3 — Roscas, ferramentas e tolerâncias (itens 9, 12, 15, 16)

## 9. Calculadora de roscas / tap drill

*   **O que faz:** Informa qual a broca correta a ser usada antes de passar o macho de rosca (ou rosca fresada) e as medidas de passo, dado o padrão da rosca (Métrica, UNC, UNF, NPT).
*   **Como funciona / fórmulas:**
    *   **Métrica (Corte):** $D_{broca} = D_{rosca} - Passo$. (Ex: M10x1.5 $\rightarrow$ Broca 8.5mm).
    *   **UNC / UNF (Corte):** $D_{broca} = D_{rosca} - \left(\frac{1}{TPI}\right)$. (Ex: 1/2"-20 UNF $\rightarrow$ Broca 0.450").
    *   **Formadoras (Laminadoras):** Exigem broca maior. Métrica: $D_{broca} = D_{rosca} - \left(\frac{Passo}{2}\right)$.
    *   **Entradas:** Tipo da rosca (Métrica, UNC, UNF), Diâmetro Nominal e Passo/Fios por Polegada (TPI). Tipo de macho (Corte vs. Formação/Laminador).
    *   **Saídas:** Diâmetro exato e comercial da broca.
*   **Como implementar:**
    *   **Entradas do usuário:** Dropdowns em cascata (Tipo da Rosca $\rightarrow$ Medida Nominal).
    *   **Validações:** Impedir passo zerado.
    *   **Dependências:** Tabela JSON interna com os padrões de roscas e equivalentes de brocas comerciais.
    *   **Esforço:** Médio (pela necessidade de tabular dados extensos, embora a fórmula seja simples para os casos onde as tabelas falham).
*   **Design de interação:**
    *   **Layout:** Estilo buscador rápido. O usuário seleciona a rosca (ex: M8) e já aparece o grande texto em destaque: "Broca: 6.8 mm".
*   **Fluxo de uso:**
    1. Usuário precisa fazer um furo rosqueado de 3/8-16 UNC.
    2. Escolhe "UNC", depois "3/8-16".
    3. O app informa "Broca recomendada de corte: 5/16 polegadas (0.3125")".
*   **Prioridade:** Alta. Uso diário. Essencial como utilitário grátis/básico.

## 12. Tabela / calculadora de tolerâncias e ajustes ISO

*   **O que faz:** Traduz as tolerâncias dimensionais dos desenhos técnicos (ex: furo H7, eixo g6) para as medidas máximas e mínimas reais de usinagem, em milésimos de milímetro.
*   **Como funciona / fórmulas:**
    *   Baseado no padrão ISO 286 ("Limits and Fits").
    *   As tolerâncias variam com a dimensão base e a letra/número (Fator de tolerância $i \approx 0.45\sqrt[3]{D} + 0.001D$). Onde letras maiúsculas definem desvios de furos (H, G, F), minúsculas para eixos (h, g, f).
    *   **Entradas:** Diâmetro nominal (mm), Classe de tolerância do Furo (ex: H7), Classe de tolerância do Eixo (opcional para achar a folga/interferência do ajuste, ex: g6).
    *   **Saídas:** Medida máxima e mínima do furo/eixo e a classificação do ajuste (Folga, Transição, Interferência).
*   **Como implementar:**
    *   **Dependências:** Evitar os cálculos (que as vezes envolvem degraus e exceções na norma). É o padrão da indústria embutir as tabelas base ISO 286-1 e 286-2 no código via JSON/SQLite.
    *   **Esforço:** Alto (para digitalizar/estruturar os dados de tabela com garantia de precisão).
*   **Design de interação:**
    *   **Layout:** Input do diâmetro + dois inputs auto-complete para classe (Furo e Eixo). Visual exibindo a zona de tolerância através de 3 "barras" coloridas dispostas verticalmente mostrando a relação (se o eixo cruza o furo ou tem folga).
*   **Fluxo de uso:**
    1. Operador recebe peça com eixo $\varnothing 50 \text{ g6}$.
    2. Ele digita "50" e seleciona "g6" para o eixo.
    3. O app informa: "Eixo 50.000mm nominal. Máximo permitido: 49.991mm. Mínimo permitido: 49.975mm".
*   **Prioridade:** Média. (Demanda muito técnica e nichada, isca média, atrai um público de preparadores de máquina ou orçamentistas experientes).

## 15. Decodificador de código de pastilha (ISO)

*   **O que faz:** Traduz o código gravado na caixa das pastilhas de metal duro (ex: CNMG 12 04 08) explicando cada letra, raio e aplicação. Evita o uso de ferramentas inadequadas.
*   **Como funciona / fórmulas:**
    *   Baseado na norma ISO 1832 de nomenclatura de insertos.
    *   Exemplo de decodificação de **CNMG120408**:
        *   **C:** Formato Rômbica 80°
        *   **N:** Ângulo de folga de 0° (inserto negativo)
        *   **M:** Classe de tolerância média
        *   **G:** Tipo de furo e quebra-cavaco
        *   **12:** Comprimento da aresta principal (12mm)
        *   **04:** Espessura (4.76mm)
        *   **08:** Raio de ponta da pastilha (0.8mm)
    *   **Entradas:** String de até 10 caracteres alfanuméricos.
    *   **Saídas:** Tradução de cada caracter individual.
*   **Como implementar:**
    *   **Entradas:** Um `QLineEdit` em letras maiúsculas, limitando pelo regex de padrão de insertos.
    *   **Dependências:** Mapeamento JSON de todas as opções da norma ISO 1832.
    *   **Esforço:** Baixo.
*   **Design de interação:**
    *   **Layout:** O usuário digita o código. Abaixo, o app lista o código em tamanho grande e usa setas/linhas para puxar uma descrição daquela parte específica da tabela ISO, com mini ícones (ex: desenhar um losango no 'C').
*   **Fluxo de uso:**
    1. Operador vai à prateleira e acha uma pastilha CCMT09T304.
    2. Digita no app e o mesmo revela seu formato e, mais vitalmente, seu raio e folga positiva.
*   **Prioridade:** Baixa. É um utilitário divertido tipo "easter egg" e muito útil para treinamentos de jovens, porém os experientes já sabem as de uso diário de cabeça.

## 16. Conversor de offset / correção de ferramenta

*   **O que faz:** Ajuda o operador a descobrir qual valor e qual sinal aritmético ele deve somar ou subtrair na tela de corretores (Wear Offsets) da máquina CNC para consertar a medida final da peça. Isso previne o erro clássico de inverter o sinal (pôr + ao invés de -) resultando em um descarte de peça de metal.
*   **Como funciona / fórmulas:**
    *   A fórmula depende muito da natureza de medição. Para torneamento de perfis externos em modo Diâmetro:
        *   **Correção X = Alvo (Desejado) - Medido (Real)**
        *   Se Alvo é $50.0$ e Mediu $50.2$, a peça está grande. Correção é $-0.2$. O operador entra com `-0.2` no Painel da Máquina (Registrador de Wear X). A ferramenta aproximará $-0.2mm$ do material.
    *   **Entradas:** Dimensão Nominal exigida, Dimensão Medida pelo paquímetro, Tipo de Operação (Torneamento Externo, Interno, Fresamento, etc).
    *   **Saídas:** Valor exato da correção (com sinal explícito).
*   **Como implementar:**
    *   **Entradas do usuário:** Alternador de modo da máquina (Torneamento Raio/Diâmetro), Alternador Externo/Interno, Medida Alvo, Medida Real.
    *   **Esforço:** Baixo. A matemática é puramente adição e subtração dependente da UX.
*   **Design de interação:**
    *   **Layout:** Muito didático. Dois cartões superiores, "O que o desenho pede?" e "O que você mediu na peça?". Embaixo um grande bloco de texto em destaque dizendo "A peça está GRANDE! Digite -0.05 no Wear de X."
*   **Fluxo de uso:**
    1. O torneiro executa o ciclo G71. Tira o paquímetro e dá 25.04mm.
    2. Ele queria 25.00mm. Entra com as medidas no app.
    3. O app responde o valor imediato `-0.04` em vermelho (para lembrar de tirar).
*   **Prioridade:** Média/Alta. Ferramenta de "hand-holding" que reduz exponencialmente a carga cognitiva e o medo de errar em iniciantes e reduz perdas em usinagens noturnas com sono.

**Fontes do Grupo 3:**
- Tolerâncias e Ajustes: ISO 286 (Limits and Fits).
- Insertos: Nomenclatura Padrão ISO 1832 de pastilhas de metal duro.
- Roscas e tap drill: Machinists' Ready Reference, Catálogos gerais de Roscas Sandvik Coromant.

---
