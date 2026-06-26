# Protocolo de Revisão Visual — FlowNC

Este protocolo define os procedimentos obrigatórios para auditar, revisar e validar a fidelidade estética e interativa das interfaces do FlowNC em relação ao contrato visual canônico (`01-PAINEL-CONTRATO-VISUAL.html`) e ao Design System.

---

## 1. Objetivo da Revisão Visual

Garantir que a experiência estética apresentada ao usuário no ambiente de produção (executável desktop) seja **100% fiel** ao design e ao fluxo do mockup homologado. Variações estéticas não autorizadas ("port aproximado") são tratadas como defeitos funcionais de software.

---

## 2. Roteiro de Inspeção Lado a Lado (Checklist)

Sempre realize a verificação com o aplicativo rodando em uma metade da tela e o mockup HTML canônico aberto na outra.

### Ferramentas de Apoio para a Inspeção:
* **Comando para abrir o Mockup Canônico no Navegador:**
  ```powershell
  Start-Process "docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html"
  ```
* **Comando para executar o aplicativo em Modo de Desenvolvimento:**
  ```powershell
  .venv\Scripts\python.exe -m flownc
  ```
* **Regra de Ouro (Mockup Primeiro):**
  Qualquer alteração visual ou de layout deve ser aplicada e validada primeiramente no arquivo do mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. É estritamente proibido alterar o app diretamente sem sincronizar o mockup previamente.


### A. Estrutura e Zonas de Layout
* **Top Bar (Cabeçalho):**
  - Título da tela ("Edições em Lote", "Editor 2D") correto e alinhado à esquerda.
  - Exibição de breadcrumbs ("Edição > ...") e do chip de pasta-fonte lembrada.
  - Ausência de seletores de configuração redundantes ou marcas estilizadas soltas.
* **Gaveta de Navegação Retrátil (`.sbnav`):**
  - Toggle de colapso funcionando (Ctrl+B) em **160ms** com suavidade.
  - Item ativo destacado em laranja com texto escuro.
  - Itens futuros ("Ferramentas" e "Referência") opacos/desabilitados, disparando apenas o aviso de "em breve" ao serem clicados.
  - Presença exclusiva do logotipo oficial `logo_flownc.png` no topo do menu.
* **Compositor de Lote (Editor):**
  - Quatro abas segmentadas (Substituir, Inserir, Renomear, Remover) formatadas como Segmented Control.
  - Visibilidade correta dos campos de âncora dependendo da opção selecionada.
  - Dica de regra na aba Remover idêntica ao contrato.

---

## 3. Critérios de Conformidade de Estilo (Design System)

Qualquer elemento visual na tela deve ser confrontado contra a tabela de tokens:

* **Cores e Acentuação:**
  - Ação Primária / Seleção: Laranja (`#E85D04`) com texto/ícone escuro (`#21130A`). **Proibido** texto branco sobre laranja.
  - Estrutura / Foco: Anel de foco azul (`--ring`) de 3px ao redor de botões e campos sob foco de teclado (`:focus-visible`).
  - Tons Cromáticos de Chips: Substituir (Laranja), Inserir (Verde), Renomear (Azul), Remover (Vermelho), Alerta (Âmbar).
* **Tipografia e Alturas:**
  - Fontes Gerais: **IBM Plex Sans**.
  - Números, Códigos CNC e G-code: **IBM Plex Mono**.
  - Alturas Estritamente Padronizadas: Botão CTA = **56px**, Botão Padrão = **44px**, Campos de Texto = **40px**, Botão Fantasma = **34px**.
* **Espaçamentos e Bordas:**
  - Margens e Paddings: Devem seguir a escala exponencial autoritativa (`4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64` px).
  - Raios de Borda: XS (2px), SM (4px), MD (8px), LG (14px).

---

## 4. Fluxo e Interatividade

* **Remoção de Elementos Legados:** Certificar-se de que não há a lista de cartões globals (`_EdicaoCard`) na parte inferior da tela Lote (ela deve ocupar toda a altura restante).
* **Interatividade dos Chips:** Clicar em um chip na listagem de arquivos deve expandir a gaveta `.exprow-expand` correspondente sob a linha do programa de forma fluida.
* **Controle Inline:** A gaveta expansível deve mostrar os botões de ação ("Editar", "Excluir") e avisos de conflito adequadamente estilizados por tipo de alteração.

---

## 5. Homologação e Assinatura Visual

Uma alteração de interface só é considerada concluída para merge quando:
1. Passa na revisão estática do `ruff check .` e `mypy`.
2. A suíte inteira de testes unitários do `pytest` termina com código 0.
3. É gerado o executável via PyInstaller (`FlowNC.exe`) e a comparação visual lado a lado é validada pelo revisor.
