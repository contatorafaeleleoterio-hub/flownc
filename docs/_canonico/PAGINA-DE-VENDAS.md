# Roteiro da Página de Vendas — FlowNC (Copy de Alta Conversão)

> **Atualizado:** 2026-06-15 (v2 — corrige a história de segurança para o modelo real
> "gravação atômica + dupla SHA-256, sem backup"; adiciona "Renomear programa em lote";
> melhora copys e oferta).
> **Público-Alvo (quem paga):** dono/gestor de oficina, ferramentaria, moldes & matrizes e
> job shop CNC. **Quem usa:** programador/operador CNC. Venda B2B — fala de tempo de máquina e
> prejuízo evitado.
> **Objetivo de Conversão:** download do teste grátis → ativação → assinatura Pro/Shop.
> **Tom:** chão de fábrica, direto, sem enrolação. Jargão real (setup, refugo, colisão, quebra
> de ferramenta, cabeçalho de segurança, Fanuc/Romi/Siemens/Haas).
> **Tese de posicionamento:** *"O editor em lote que o seu CAM não tem."*

---

## 1. Hero (acima da dobra — impacto imediato)

*   **Superheadline (contexto):** SOFTWARE DE PRODUTIVIDADE PARA O CHÃO DE FÁBRICA
*   **Headline (≤45 caracteres):**
    > **Edite 50 programas CNC numa tacada só.**
    > *(alternativa A/B, ângulo de dor: "Máquina parada por erro de G-code?")*
*   **Subheadline:**
    > Pare de abrir programa por programa no Bloco de Notas. Com o **FlowNC**, sua equipe
    > padroniza cabeçalhos, troca ferramentas e ajusta parâmetros em **dezenas de arquivos de
    > uma vez** — com **conferência exata antes de gravar** e **gravação à prova de corrupção**.
    > O que levava horas, agora leva segundos.
*   **Selos de confiança (logo abaixo do botão):**
    *   ✓ Teste grátis 14 dias — sem cartão
    *   ✓ Roda 100% offline (direto do pendrive)
    *   ✓ Não substitui seu CAM — complementa
*   **CTA primário (botão laranja):** `[ Baixar teste grátis ]`
*   **CTA secundário (link discreto):** `Ver demonstração de 60 segundos →`

> *Nota de copy:* um único CTA primário (laranja `#E85D04`) repetido na página inteira.
> Sem botões concorrentes na dobra.

---

## 2. Barra de prova social (faixa fina abaixo do hero)

*   **Texto:** Em uso por ferramentarias e job shops no Brasil • Compatível com Fanuc, Romi,
    Siemens, Haas, Heidenhain, Mach3/4, Fagor e Mitsubishi • Padrão ISO 6983.
*   *(Quando houver: nº de oficinas no beta, nº de programas já editados com segurança,
    logotipos de clientes — manter honesto à fase atual.)*

---

## 3. A dor financeira × a solução (Problema → Agitação → Solução)

A usinagem de precisão não perdoa improviso. Cada dor abaixo é seguida do contraste imediato
com o FlowNC.

### Dor 1 — Setup manual e máquina parada
*   **O problema:** seu programador perde horas abrindo dezenas de `.NC`/`.TAP` no Bloco de
    Notas para trocar um refrigerante (`M08`), ajustar um avanço (`F`) ou inserir uma rotação
    (`G68`) depois do zero-peça (`G54`). Máquina esperando código é dinheiro indo pro ralo.
*   **FlowNC:** aplique a mesma alteração em todos os arquivos selecionados de uma vez.
    Horas de trabalho repetitivo viram segundos de processamento.

### Dor 2 — Medo da colisão e da peça refugada
*   **O problema:** um erro bobo de digitação — trocar um `M8` e acertar um `M80` por engano,
    ou esquecer o ponto decimal num avanço — pode custar uma batida de cabeçote de R$ 15.000,
    quebrar uma fresa de metal duro importada e atrasar a entrega do molde.
*   **FlowNC:** segurança por **prevenção, não por remendo**. A tecnologia **Borda CNC** entende
    a gramática do G-code e impede substituições parciais ou acidentais (`M8` nunca vira `M80`).
    Antes de gravar qualquer linha, o app faz uma **varredura real** e mostra uma **Conferência
    em tela com os números exatos** do que vai mudar. Você só publica depois de ver — sem
    surpresa no metal.

### Dor 3 — Dependência da memória do programador
*   **O problema:** se o programador principal falta, o padrão de cabeçalho de segurança de cada
    centro (Fanuc, Siemens, Haas, Romi) some junto. Os arquivos saem inconsistentes e geram
    retrabalho no setup.
*   **FlowNC:** monte a **Biblioteca de Códigos** da oficina e salve **Receitas de Lote**
    (presets) por máquina. Qualquer operador carrega o perfil certo e aplica as correções
    padronizadas na hora — o conhecimento fica na empresa, não na cabeça de uma pessoa.

---

## 4. Como funciona (3 passos)

1.  **Selecione** a pasta com os programas e monte as edições (trocar, inserir, padronizar,
    renomear) — uma ou várias de uma vez.
2.  **Confira** na tela os números exatos: quantos arquivos, quantas ocorrências, o que muda em
    cada um. Nada é gravado ainda.
3.  **Publique.** O FlowNC grava de forma atômica e verificada — em segundos, com a barra de
    progresso mostrando cada arquivo.

---

## 5. Benefícios e diferenciais

*   **Substituição segura (Borda CNC):** o sistema entende a gramática do G-code e diferencia
    `T1` de `T1.0`, `M8` de `M80` — fim das edições que pegam o código errado.
*   **Gravação à prova de corrupção (atômica + dupla SHA-256):** o FlowNC escreve o arquivo
    novo num temporário, confere o hash de integridade **duas vezes** e só então substitui o
    original. Ou o arquivo sai 100% íntegro, ou o original nem é tocado — **nunca existe arquivo
    pela metade**, mesmo se faltar energia no meio.
*   **Confira antes de gravar:** a tela de Conferência mostra os números reais da varredura
    antes de qualquer escrita. Você decide com o dado na frente.
*   **Renomear programas em lote:** troque o número do programa com **auto-incremento**
    (`O0001`, `O0002`, `O0003`…) e o FlowNC renomeia o **arquivo no disco** junto — tudo-ou-nada
    (ou renomeia todos, ou nenhum) e **sem sobrescrever** arquivo existente.
*   **Histórico de publicações:** registro do que foi publicado, quando e em quais arquivos —
    rastreabilidade para auditar o que a equipe fez.
*   **100% portátil e offline:** o chão de fábrica vive sem internet boa. O FlowNC roda direto
    do pendrive ou do PC do programador, sem instalação complexa e sem conexão.
*   **Complementa qualquer CAM:** não substitui Mastercam, PowerMill, NX, Fusion 360 ou WorkNC —
    faz o trabalho em lote que o CAM não faz, sem você ter que recalcular e reexportar tudo.

---

## 6. Demonstração visual (mockup interativo)

*   **Interface premium:** apresentação limpa baseada no visual aprovado **v4 (Precisão Laranja)**.
*   **Mini-simulador ao vivo na página:**
    1.  **Esquerda:** G-code original fora do padrão (ex.: cabeçalho sem `G21 G90`).
    2.  **Centro:** a ação de lote aplicada (ex.: "Inserir cabeçalho padrão após `G54`").
    3.  **Direita:** G-code final padronizado e seguro.

---

## 7. Prova social (fase beta)

> **Caso de uso — Ferramentaria em Joinville (beta):**
> *"Estávamos adaptando o cabeçalho de 45 programas de um molde automotivo para um novo centro
> Romi. No manual levaríamos umas 2h30 e sempre tinha o risco de esquecer de ligar o
> refrigerante `M08` em alguma linha. Com o FlowNC fizemos o lote inteiro em 40 segundos e
> rodamos na máquina com total segurança."*
> — **Ricardo A., Supervisor de Usinagem**

*   *(Acrescentar novos depoimentos reais conforme o beta avança. Não inventar clientes —
    credibilidade no nicho CNC se perde rápido.)*

---

## 8. Planos e preços (sem pegadinha)

> **Preços de lançamento.** Mensal ou anual (anual = ~2 meses grátis).

| **Free** | **Pro** (programador) | **Shop** (oficina) — *o mais vendido* |
| :--- | :--- | :--- |
| **R$ 0** | **R$ 59/mês** · ou R$ 590/ano | **R$ 149/mês** · ou R$ 1.490/ano |
| Para testar e lotes pequenos. | Para o programador de alta produtividade. | Para a equipe do chão de fábrica. |
| • Substituições simples em lote<br>• Até 5 arquivos por lote<br>• Conferência antes de gravar | • Lote de edições **ilimitado**<br>• Renomear em lote (auto-incremento)<br>• Biblioteca de códigos<br>• Receitas/Presets por máquina<br>• Histórico de publicações | • Tudo do Pro para **até 3 PCs**<br>• Suporte prioritário (WhatsApp/e-mail)<br>• Licença flutuante para a equipe |
| `[ Baixar grátis ]` | `[ Assinar Pro ]` | `[ Assinar para a oficina ]` |

> **Licença Perpétua (vitalícia):** instalação local única por **R$ 1.190** — sem mensalidade,
> com **1 ano de atualizações** incluso. Para quem prefere pagar uma vez.
>
> **Garantia incondicional de 30 dias:** se o FlowNC não economizar horas de setup já na
> primeira semana, devolvemos 100% do valor. Risco zero.
>
> 🔒 Pagamento seguro via **Stripe** — **Pix**, cartão ou boleto. **Nota fiscal** emitida em
> toda compra.

> *Nota de copy:* destacar a coluna **Shop** ("o mais vendido") com borda/realce. A perpétua de
> R$ 1.190 ancora o valor e faz a assinatura parecer barata.

---

## 9. FAQ (objeções do chão de fábrica)

*   **Precisa de internet pra funcionar?**
    Não. Depois de ativado, o FlowNC roda 100% offline — direto do PC do programador ou de um
    pendrive. A ativação tem período de carência offline, porque sabemos que o chão de fábrica
    nem sempre tem sinal.

*   **O app pode corromper meus arquivos?**
    Não. A gravação é **atômica**: o FlowNC escreve o arquivo novo num temporário, valida a
    integridade com **SHA-256 (duas vezes)** e só então substitui o original. Se faltar energia
    ou der qualquer erro no meio, o original fica intacto — nunca existe arquivo gravado pela
    metade.

*   **Tem como desfazer uma edição?**
    A segurança do FlowNC é por **prevenção**: você vê a **Conferência exata antes de gravar** e
    só publica depois de aprovar — então não há surpresa pra desfazer. Seus arquivos originais
    continuam sendo sua fonte de verdade no PC/rede da empresa; se precisar reverter uma troca,
    basta rodar o lote inverso. *(O FlowNC não mantém uma cópia de backup própria — a decisão é
    consciente, pra não bagunçar a sua organização de arquivos.)*

*   **Quais controles/comandos são suportados?**
    Todos os baseados no padrão **ISO 6983** — Fanuc, Haas, Romi, Siemens, Heidenhain, Mach3/4,
    Fagor, Mitsubishi. O FlowNC trabalha sobre o arquivo de texto do programa.

*   **Ele substitui meu CAM (Mastercam, Fusion 360, PowerMill…)?**
    Não. É um utilitário **complementar**. O CAM gera os programas; quando você precisa fazer a
    mesma edição em dezenas deles (trocar `T1` por `T5`, ajustar avanços de última hora,
    padronizar cabeçalho), o FlowNC resolve em segundos — sem recalcular e reexportar tudo.

*   **Como funciona o pagamento e a nota fiscal?**
    Pix, cartão ou boleto via Stripe. Emitimos **nota fiscal** em toda compra. Planos mensais ou
    anuais, cancela quando quiser.

*   **E se eu não gostar?**
    Garantia de **30 dias**: devolvemos 100% do valor, sem perguntas.

---

## 10. Rodapé e captura de leads

*   **Chamada final (CTA de fechamento):** "Chega de perder tempo de máquina e arriscar batida
    com edição manual. Baixe o teste grátis e edite seu primeiro lote hoje."
*   **CTA:** `[ Baixar teste grátis ]`
*   **Newsletter técnica:**
    *   **Chamada:** "Dicas práticas de programação G-code e macros CNC, direto no seu e-mail."
    *   **Campos:** Nome · E-mail corporativo.
    *   **Botão:** `[ Quero as dicas ]`

---

## Princípios de copy aplicados (referência)
- **Clareza > esperteza:** headline diz o resultado; subhead diz o mecanismo + o ganho.
- **PAS** (Problema → Agitação → Solução) nas dores; cada feature vira benefício ("pra que serve").
- **Especificidade vende:** números reais (50 programas, 40 segundos, R$ 15.000 de batida).
- **Reversão de risco** perto do preço (garantia 30 dias) e atrito baixo no topo (sem cartão).
- **Um CTA primário** repetido; cor de ação exclusiva (laranja).
- **Ancoragem de preço** (perpétua alta torna a assinatura "barata"); destaque do plano-âncora.
- **Honestidade factual:** só prometer o que o produto faz hoje (sem backup; segurança por
  conferência + gravação atômica). Promessa falsa em página de vendas destrói confiança no nicho.
