# Aprendizados, Contexto e Diretrizes: Animação de Demonstração do FlowNC (Roteiro 6 Programas)

**Data do Registro:** 2026-07-14  
**Status / Contexto:** Auditoria de aprendizados após a primeira iteração de animação leve (`_sessao/demo-anim.html`) para o site de vendas v3.  
**Alvo da Demonstração:** Roteiro de Vídeo / Demonstração dos 6 Programas (`01-ROTEIRO-DEMO-6-PROGRAMAS.md`).

---

## 1. Localização do Roteiro Base (Fonte de Verdade da Lógica)

O roteiro passo a passo validado, que dita exatamente quais cliques, preenchimentos de campos e reações do sistema devem acontecer na demonstração, encontra-se em:

- **Caminho Absoluto Windows:** `c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\marketing\recurso_visuais\roteiro_videos\01-ROTEIRO-DEMO-6-PROGRAMAS.md`
- **Caminho Relativo (no Repositório):** `docs/marketing/recurso_visuais/roteiro_videos/01-ROTEIRO-DEMO-6-PROGRAMAS.md`

> **Resumo dos 9 Passos do Roteiro:**
> 1. Tela inicial aberta na aba **Substituir** com Área de Trabalho vazia (`#empty-state`).
> 2. Clique em **Adicionar Programas ao Editor**, abrindo a gaveta lateral e importando a pasta `PECAS_LOTE_07` (6 arquivos `O1001.nc` a `O1006.nc`).
> 3. Clique no checkbox mestre (`#chk-all`) no cabeçalho da tabela para marcar os 6 arquivos simultaneamente.
> 4. Na aba **Substituir**, preenchimento de `De: T02` para `Para: T05` e aplicação da alteração em lote (surgimento do chip laranja nas 6 linhas).
> 5. Desmarcação geral, seleção de 4 programas (`O1001` a `O1004`), mudança para a aba **Inserir**, preenchimento de `Bloco: M08` e `Posição: Após T05`, e aplicação em lote (chip verde empilhado).
> 6. Seleção individual de `O1006.nc`, mudança para a aba **Renomear**, digitação do prefixo `PECA_LOTE07_` (Nº inicial 1) e aplicação (chip azul com prévia `O1006.nc → PECA_LOTE07_001`).
> 7. **Demonstração do Alerta de Colisão de Nomes:** Seleção de `O1005.nc` na mesma aba Renomear com Nº inicial 1, causando colisão (`PECA_LOTE07_001` repetido). Disparo do banner vermelho bloqueante (`#blocker-banner`), desabilitação do botão `Executar` no rodapé (`P4`), correção via clique no ícone de lápis (`✎`) no chip em colisão, alteração para Nº inicial `2` e resolução do conflito.
> 8. Expansão da linha `O1001.nc` para exibir a gaveta de detalhes legível (`.exprow-expand`).
> 9. Conferência do rodapé de resumo (`.resumo-bar` exibe: 12 alterações em 6 arquivos, 0 avisos) e clique em **Executar (12)**. Abertura do modal de confirmação (`#modal-confirm`), verificação atômica SHA-256 (`#modal-progress`) e exibição do relatório de 100% de sucesso (`#modal-report`).

---

## 2. Contexto e Objetivo com a Animação no Site (`site/v3/`)

### Por que criar uma Animação Web Interativa em vez de um Vídeo Gravado (MP4)?
1. **Desempenho Extremo e Peso (KBs vs. MBs):** Um vídeo de tela de 90 segundos em Full HD/4K, por mais comprimido que seja, pesa entre **20 MB e 50 MB**. Isso penaliza o tempo de carregamento da página de vendas (`site/v3/index.html`), prejudica o ranqueamento de SEO (Lighthouse / Core Web Vitals) e consome os dados móveis de quem acessa o site pelo celular no chão de fábrica. Uma demonstração animada em código web (HTML/CSS/JS + SVG) pesa **menos de 50 KB total** — carregamento instantâneo (< 50 ms) em qualquer conexão.
2. **Qualidade Vetorial Infinita (Sem Blur/Pixelagem):** Imagens e vídeos sofrem com compressão e borram os textos dos códigos G-code (`G54`, `T05`, `M08`), principalmente em telas Retina ou monitores industriais. Uma animação baseada no DOM renderiza fontes vetoriais nítidas (`Inter` e `Consolas/Cascadia Code`) em qualquer resolução.
3. **Transição Crítica para "Modo Interativo (Assumir Controle)":** O maior diferencial da animação sobre um vídeo é que ela permite o **híbrido de Demonstração + SandBox**. O visitante assiste aos cliques automáticos guiados pela timeline e, a qualquer momento, clica no botão *"Assumir Controle"* para pausar a narração e testar seus próprios cliques, selecionando arquivos e experimentando a fluidez da interface sem precisar baixar o app antes.
4. **Alinhamento ao Posicionamento de Marketing (Sem Promessas Falsas de Tempo):** O FlowNC é vendido para técnicos fresadores, programadores e donos de usinagem com base na **redução da fadiga mental, eliminação do estresse visual de editar arquivos no Bloco de Notas e segurança anti-erro humano** (ver `LESSONS.md` - sessão 11). A animação evidencia visualmente a clareza dos *Chips* de alteração planejada e o bloqueio automático contra sobrescrita de nomes, provando na prática por que o software protege a produção.

---

## 3. Os Aprendizados e a Falha da V1 (Por que não ficou boa)

Ao analisarmos a primeira tentativa de criação da animação (`_sessao/demo-anim.html`), identificamos a causa exata de a interface ter parecido "totalmente outro design":

### Aprendizado 1: O Perigo da Recriação Paralela de Markup (O "Efeito Cópia Simplificada")
- **O que foi feito na V1:** Em vez de utilizar o HTML original da aplicação, tentamos escrever um HTML limpo e simplificado "do zero" dentro de `demo-anim.html`, usando classes inventadas ou aproximadas (como `.editor-card`, `.work-card`, `.tabs-bar`, `.fin`, etc.) com regras CSS isoladas.
- **Por que falhou:** O FlowNC possui um **Contrato Visual altamente refinado, complexo e rigoroso (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`)**, que contém milhares de linhas de CSS canônico, sombras calibradas, gradientes de borda, estrutura de grid vetorial, modais com `backdrop-filter`, tabelas com colunas precisamente alinhadas e micro-espaçamentos de tipografia.
- **O Resultado Visual:** Qualquer tentativa de re-implementar ou aproximar esse design na mão resulta no que parece "um clone barato" ou uma "página diferente do aplicativo real". Para o usuário final e para o contrato da Versão 4, isso é inaceitável.

### Aprendizado 2: O Contrato Visual (`01-PAINEL-CONTRATO-VISUAL.html`) é Inviolável e Reutilizável
- Conforme ditado em `AGENTS.md` e em todos os protocolos do projeto, o arquivo **`01-PAINEL-CONTRATO-VISUAL.html` é a FONTE DE VERDADE ÚNICA** da interface. É o mesmo arquivo que é renderizado em produção dentro da janela nativa do Windows via `QWebEngineView` (`web_shell.py`) e que serve de base para as demos do site (`site/v3/demo.html`).
- **A Regra de Ouro:** A animação **NUNCA DEVE CRIAR SUA PRÓPRIA INTERFACE VISUAL OU CSS DE LAYOUT**. Ela deve usar 100% o próprio Contrato Visual original como base intacta.

### Aprendizado 3: A Arquitetura Correta para a Animação Perfeita — O "Robô Fantasma" (Timeline Driver)
- Para que a animação da demonstração seja perfeita, idêntica ao aplicativo real e leve, devemos usar o **padrão de Injeção de Automação (Engine/Driver)**:
  1. **A Base Visual:** Copia-se ou importa-se a estrutura **exata e integral** de `01-PAINEL-CONTRATO-VISUAL.html` (ou de `site/v3/demo.html`, que já possui todos os estilos e elementos canônicos da tela de Edições em Lote).
  2. **A Camada Sobreposta (Timeline Driver):** Em vez de reescrever a tela, injeta-se apenas um script e um elemento vetorial de cursor (`<div id="demo-cursor">👆</div>`) **acima do DOM canônico original**.
  3. **Simulação Realista por Ações Nativas:** A engine de timeline move o cursor em coordenadas relativas (`getBoundingClientRect()`) até os botões reais do Contrato (`#sub-from`, `#chk-all`, `#tab-ren`, `.exprow`) e dispara **eventos nativos de clique ou digitação (`el.click()`, `el.value = ...; el.dispatchEvent(new Event('input'))`)** nos próprios elementos originais do Contrato.
- **Consequência:** Como é o próprio Contrato Visual original reagindo ao cursor automatizado, **100% da identidade visual, das transições, das cores e das sombras serão rigorosamente idênticas ao produto real**, mantendo o arquivo final ultra leve (< 50 KB) e resolvendo em definitivo a divergência de design.

---

## 4. Diretrizes e Checklist Prático para a Implementação Futura da Animação

Quando formos gerar a versão final definitiva de `demo-anim.html` (ou atualizar a engine no site), o agente ou programador deverá seguir rigorosamente este checklist:

1. [ ] **Partir da Estrutura Canônica:** Copiar na íntegra o bloco `<style>` e a estrutura `<body>` do arquivo `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (ou o HTML canônico correspondente da aba Edições em Lote). Não criar classes CSS de layout ou cores de fundo ad-hoc.
2. [ ] **Manter os IDs Canônicos Originais:** O roteiro de validação (`01-ROTEIRO-DEMO-6-PROGRAMAS.md`) já mapeou os IDs e classes oficiais do Contrato. A engine de animação deve referenciar exatamente esses seletores originais.
3. [ ] **Adicionar a Camada do Scrubber / HUD sem Alterar o Layout Principal:** O painel inferior de controles (`▶ Play/Pause`, `Scrubber` de tempo e botão `🖱️ Assumir Controle`) deve ser acoplado na extremidade inferior (`position: fixed; bottom: 0; width: 100%; z-index: 9999`) sem empurrar ou deformar a grade original da Área de Trabalho do FlowNC.
4. [ ] **Gerenciamento de Estado Limpo ao Alternar Modos:**
   - No **Modo Automático (Roteiro)**: O cursor vetorial (`#sim-cursor`) assume o controle, os inputs do DOM recebem `pointer-events: none` ou `readonly` para evitar interferências acidentais durante a reprodução, e a timeline aciona os passos de 1 a 9 no tempo certo.
   - No **Modo Interativo (Assumir Controle)**: A timeline é interrompida (`clearInterval`), o cursor animado é ocultado com `opacity: 0`, e todos os inputs/checkboxes/abas do Contrato Visual são liberados com `pointer-events: auto` para que o usuário interaja com a lógica real da interface.
5. [ ] **Validação com o Mestre:** Sempre apresentar a prévia e certificar que nenhum elemento visual (fontes, cantos arredondados, cores do Dark Mode `#080C14` / `#111827`) divergiu sequer 1 pixel do Contrato Canônico.
