# Roteiro Otimizado da Página de Vendas (Copy de Alta Conversão)

> **Público-Alvo Principal:** Proprietários, gerentes de produção e chefes de ferramentaria de oficinas de usinagem CNC (B2B, tomadores de decisão financeira).
> **Objetivo de Conversão:** 10%+ (Downloads de teste grátis / captação de leads e assinaturas Pro/Shop).
> **Linguagem:** Jargão técnico real do chão de fábrica (setup de máquina, refugo, colisão, quebra de ferramenta, cabeçalhos de segurança, dialeto Fanuc/Romi/Siemens).

---

## 1. Hero Section (Acima da Dobra — Impacto Imediato)

*   **Superheadline (Contexto):** SOFTWARE DE PRODUTIVIDADE PARA CHÃO DE FÁBRICA
*   **Headline (Máximo de 45 caracteres):**
    > **Máquina parada por erro de G-code?**
*   **Subheadline:**
    > Pare de editar programas NC um por um no Bloco de Notas. Com o **FlowNC**, sua equipe padroniza cabeçalhos, altera ferramentas e adapta parâmetros de dezenas de arquivos de uma só vez, com **backup versionado automático** e **risco zero de colisão por erro de digitação**.
*   **Elementos de Confiança rápidos (abaixo do botão):**
    *   ✓ Download Grátis (Teste de 14 dias)
    *   ✓ Funciona 100% Offline (Direto do Pendrive)
    *   ✓ Sem Cartão de Crédito
*   **CTA Primário (Botão Laranja):** `[ Baixar Versão de Teste Seguro ]`
*   **CTA Secundário (Link sutil):** `Ver demonstração prática (60 segundos)`

---

## 2. A Dor Financeira vs A Solução (Cálculo do Prejuízo)

A usinagem de alta precisão não aceita improviso. Apresentamos as dores reais do gestor com o contraste imediato do FlowNC:

### Dor 1: O Gargalo do Setup Manual e Máquina Parada
*   **O Problema:** Seu programador perde horas abrindo dezenas de arquivos `.NC` ou `.TAP` no Bloco de Notas para alterar um refrigerante (`M08`), adaptar um avanço (`F`) ou inserir um bloco de rotação (`G68`) após o zero-peça (`G54`). Máquina esperando código é dinheiro indo para o ralo.
*   **A Solução FlowNC:** Aplique substituições complexas em lote para todos os arquivos selecionados de uma só vez. Horas de trabalho repetitivo viram segundos de processamento automático.

### Dor 2: O Medo da Colisão e Peça Refugada
*   **O Problema:** Um simples erro de digitação (substituir um `M8` que acaba alterando um `M80` por engano, ou esquecer um ponto decimal em um avanço) pode custar uma batida de cabeçote de R$ 15.000,00 ou quebrar uma fresa de metal duro importada, atrasando a entrega do molde.
*   **A Solução FlowNC:** Segurança em primeiro lugar. A tecnologia **Borda CNC** impede substituições parciais ou acidentais de códigos. Antes de gravar qualquer linha no metal, o app executa uma varredura real nos arquivos e gera uma **Conferência em Tela** com números exatos. Além disso, os originais são salvos em um backup versionado de segurança.

### Dor 3: Dependência da Memória do Programador
*   **O Problema:** Se o programador principal faltar, o padrão de cabeçalho de segurança de cada centro de usinagem (Fanuc, Siemens, Haas, Romi) fica perdido. Os arquivos são editados de forma inconsistente, gerando retrabalho no setup da máquina.
*   **A Solução FlowNC:** Crie uma **Biblioteca de Códigos** da oficina e salve **Receitas de Lote** (presets) para cada máquina. Qualquer operador consegue carregar o perfil da máquina e aplicar as correções corretas instantaneamente.

---

## 3. Benefícios Técnicos e Diferenciais do FlowNC

*   **Substituição Segura (Borda CNC):** O sistema entende a gramática do G-code. Ele sabe diferenciar `T1` de `T1.0` ou `M8` de `M80`, eliminando edições incorretas.
*   **Gravação Atômica e SHA-256:** O FlowNC grava os arquivos temporariamente (`.tmp`), verifica o hash de integridade SHA-256 e apenas substitui o original após ter 100% de certeza que o arquivo não foi corrompido.
*   **Toda Gravação Tem Volta:** Se algo não funcionar como esperado na máquina, vá até a tela de **Histórico** e clique em **"Restaurar Originais"** para reverter a publicação instantaneamente.
*   **100% Portátil e Offline:** O chão de fábrica costuma ter sinal de internet ruim. O FlowNC roda direto de um pendrive, sem precisar de instalação complexa ou conexão ativa.
*   **Compatível com Qualquer CAM:** Não substitui o seu Mastercam, PowerMill, NX ou WorkNC. Ele é o complemento perfeito para fazer o trabalho em lote que o CAM não faz.

---

## 4. Demonstração Visual e Mockup Interativo

*   **Interface Premium:** Apresentação limpa baseada no mockup **v4 (Precisão Laranja)**.
*   **Mini-simulador Interativo:** Na página de vendas, o usuário pode ver uma demonstração ao vivo:
    1. Lado Esquerdo: Código CNC original desordenado (ex: falta de `G21 G90` no cabeçalho).
    2. Centro: Ação de lote aplicada (ex: "Inserir cabeçalho padrão após G54").
    3. Lado Direito: Código CNC final padronizado e seguro.

---

## 5. Depoimentos e Estudo de Caso (Fase Beta)

> **Caso de Estudo: Ferramentaria Joinville**
> *"Estávamos adaptando cabeçalhos de 45 programas de uma peça de molde automotivo para um novo centro de usinagem Romi. No processo manual, levaríamos cerca de 2 horas e meia e sempre havia o risco de esquecer de ligar o refrigerante M08 em alguma linha. Com o FlowNC, fizemos o lote inteiro em 40 segundos e rodamos na máquina com total segurança."*
> — **Ricardo A., Supervisor de Usinagem**

---

## 6. Planos e Preços Transparentes (Sem pegadinhas)

| Plano Free | Plano Pro (Individual) | Plano Shop (Oficinas) |
| :--- | :--- | :--- |
| **R$ 0** | **R$ 59** /mês | **R$ 149** /mês |
| Para testes rápidos e pequenos lotes. | Para programadores autônomos de alta produtividade. | **O mais vendido.** Ideal para a equipe do chão de fábrica. |
| • Substituições simples em lote<br>• Limite de até 5 arquivos por lote<br>• Backup de segurança básico | • Lote de edições **ilimitado**<br>• Biblioteca de códigos personalizada<br>• Receitas persistidas (Presets)<br>• Histórico completo com 1 clique para restaurar | • Tudo do Pro para **até 3 computadores**<br>• Suporte prioritário via WhatsApp/E-mail<br>• Licença flutuante flexível para equipe |
| `[ Baixar Grátis ]` | `[ Assinar Pro ]` | `[ Assinar para minha Oficina ]` |

> *Também disponível:* **Licença Perpétua (Vitalícia)** para instalação local única por R$ 1.190,00 (sem mensalidades, com 1 ano de atualizações gratuitas).
> **Garantia Incondicional de 30 Dias:** Se o FlowNC não economizar horas de setup na primeira semana, devolvemos todo o seu dinheiro.

---

## 7. Perguntas Frequentes (FAQ do Chão de Fábrica)

*   **O FlowNC precisa de internet para funcionar?**
    Não. Ele foi desenvolvido especificamente para o chão de fábrica. Uma vez ativado, ele funciona de forma 100% offline, rodando direto da máquina do programador ou de um pendrive.
*   **Quais controles e comandos são suportados?**
    Todos os controles baseados no padrão ISO 6983 (Fanuc, Haas, Romi, Siemens, Heidenhain, Mach3/4, Fagor, Mitsubishi). O sistema interpreta a sintaxe do arquivo de texto puro.
*   **O app pode corromper meus arquivos originais?**
    Não. Toda vez que você confirma uma publicação em lote, o FlowNC faz uma cópia idêntica do arquivo original para uma pasta de backup versionada (com data e hora). Além disso, a gravação é atômica (só substitui o arquivo original quando a escrita do novo arquivo é concluída com sucesso e validada por SHA-256).
*   **Ele substitui o meu software de CAM (Mastercam, Fusion 360, etc)?**
    Não. O FlowNC é um utilitário complementar. O software de CAM gera os programas, mas quando você precisa realizar edições idênticas em dezenas de programas de uma vez (como trocar o número de uma ferramenta de T1 para T5 ou ajustar avanços de corte de última hora), o FlowNC faz isso em segundos, enquanto no CAM você teria que recalcular e exportar todos os programas novamente.

---

## 8. Rodapé e Captura de Leads (Newsletter Técnica)

*   **Chamada Final:** "Chega de perder tempo de máquina e arriscar batidas com edição manual."
*   **Formulário de Newsletter:**
    *   **Chamada:** "Quer dicas práticas de programação G-code e macros CNC?"
    *   **Campos:** Nome | E-mail corporativo.
    *   **Botão:** `[ Inscrever-se ]`
