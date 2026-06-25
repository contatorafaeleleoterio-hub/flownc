# Referência Completa — I0: Redesenhar o Protótipo Visual
> Documento de consulta para execução do mockup. Consolida todas as decisões, dinâmicas e regras de design
> de todos os planos. Fonte: `PROPOSTA-REDESIGN-LOTE.md` + `design.md` + `PLAN.md` + decisões do Mestre.

---

## 1. O QUE ENTREGAR

Um único arquivo HTML: `mockups/FlowNC_painel_final_aprovado.html` — estendido para ter **5 telas navegáveis**.

- **Tela Lote** — alta fidelidade (tudo clicável e com estado)
- **Tela Editor** — esqueleto suficiente para travar navegação e a nova barra de busca
- **Tela Códigos** — esqueleto com 2 seções visíveis
- **Tela Histórico** — esqueleto
- **Tela Verificar** — esqueleto com chips e tabela de relatório

Não altera nenhum código Python. É só o HTML.

---

## 2. DESIGN SYSTEM (regras invioláveis)

| Elemento | Regra |
|----------|-------|
| Tema | CLARO — "Precisão Laranja" |
| Fonte | IBM Plex Sans (textos) + IBM Plex Mono (códigos) |
| Cor de marca | Azul |
| Cor de ação | Laranja **#E85D04** — **exclusivo do botão "Executar alteração"**. Nada mais pode ser laranja. |
| Ações secundárias | Estilo neutro/ghost — nunca laranja |
| Ícones | Desenhados via código (QPainter no app / SVG inline no HTML) — **nunca emoji ou fonte de ícone** (vira quadradinho no Windows) |
| Não usar | Tema escuro, fontes via CDN (Outfit/Space Grotesk), laranja #FF6B00 |

---

## 3. ESTRUTURA DA TELA (do topo para baixo)

### 3.1 Cabeçalho global (faixa escura slate #2B3A4A)
- **Só a logo FlowNC**
- O botão "i" foi descartado
- "Abrir configuração" e "Salvar configuração" **não ficam aqui** — ficam dentro da seção Lote (ver 4.1)

---

### 3.2 Menu lateral = GAVETA

**Comportamento:**
- Por padrão: **fechada e invisível** (nem ícones aparecem, nada ocupa espaço)
- No topo da tela fica **só uma seta/ícone de menu** para abrir
- Ao clicar: gaveta abre empurrando o conteúdo para o lado (PUSH — não flutua por cima)
- Aberta: seta vira, clicar fecha
- Ao fechar: some completamente, conteúdo ocupa a largura toda
- **Atalho:** Ctrl+B abre/fecha
- **Primeira vez:** abre expandida automaticamente (para o operador descobrir as 5 telas)
- **Depois:** lembra o último estado (aberta ou fechada)

**Conteúdo quando aberta:**
- 5 itens: Lote · Editor · Códigos · Histórico · Verificar
- Cada item: ícone + nome
- Item ativo: destaque com barra laranja

**Implementação em HTML:** classe no `body` + transição CSS + JS para Ctrl+B e localStorage

---

### 3.3 Stepper (só aparece dentro da tela Lote)
- Faixa cinza/slate abaixo do título da tela
- 3 passos: **Configurar alterações → Selecionar programas → Revisar e executar**
- É **indicador de progresso** (mostra em qual passo o operador está)
- **Nunca trava a ordem** (operador pode ir e voltar livremente)
- **Nunca laranja** (cinza sempre)
- Em 1280px: vira faixa fina com os 3 nomes menores

---

## 4. TELA DE LOTE (alta fidelidade)

### 4.1 Layout das duas colunas

Dois painéis lado a lado com **divisória arrastável (splitter)** no meio:

| Coluna esquerda | Coluna direita |
|----------------|----------------|
| Compositor + Receita | Programas |
| Maior — foco visual | Dinâmica/ajustável |

**Regras da divisória:**
- Cada coluna tem largura mínima (nenhuma colapsa a zero)
- Duplo-clique na divisória: reseta para a proporção padrão (esquerda maior)
- Posição lembrada entre sessões (localStorage no HTML / QSettings no app)

**Implementação em HTML:** splitter arrastável em JS ajustando `flex-basis` das colunas

---

### 4.2 Coluna esquerda — Compositor + Receita

**Cabeçalho da seção "EDITAR LOTE":**
- Botões **"Abrir configuração"** e **"Salvar configuração"** no canto direito desta seção (não no topo global)

**Compositor com 4 abas:**

| Aba | O que faz |
|-----|-----------|
| Substituir código | Campo "De" + campo "Para" |
| Inserir bloco | Campo de bloco multilinhas + posição (antes/depois/substituir) |
| Renomear programa | Regras: 1 por vez, extensão preservada, auto-incremento, nome repetido bloqueia publicação |
| Remover código | Remove **só o código informado** — preserva o resto da linha. Mesma mecânica do Substituir, mas o campo "Para" fica vazio |

**Regras dos campos de código:**
- Aceitam qualquer valor digitado — **não exigem que o código esteja na biblioteca**
- A biblioteca aparece como **sugestão automática** enquanto digita (autocomplete)
- Se o código digitado não estiver na biblioteca: aparece opção "Salvar 'XXX' na biblioteca?"

**Botão abaixo do compositor:**
- **"Adicionar alteração"** (não "Adicionar ao lote")

---

**Receita (lista de alterações montadas):**

Cartões read-only com:
- Número da alteração `[NN]`
- Resumo do que faz
- Escopo: "N programas"
- Ações: **Editar / Duplicar / Excluir**
- Clicando Editar: reabre no compositor com os campos pré-preenchidos (banner "Atualizando alteração X" + botão "Atualizar")

**Acordeão dentro do cartão:**
- Lista de programas desse cartão: Nome | Data modificado | Tamanho | Botão lixeira
- Divisória de 1px entre linhas

**Cartão com alteração órfã (sem programas atribuídos):**
- Fundo âmbar
- Ícone ⚠ visível
- Texto explicando o problema
- 2 botões inline: **"Atribuir marcados"** e **"Remover alteração"**
- **Bloqueia o botão "Executar alteração"** enquanto existir

---

### 4.3 Coluna direita — Painel de Programas

**Conceito: espelho ao vivo da pasta configurada**
- A pasta já está pré-configurada (faz parte do fluxo diário)
- A lista abre direto, sem precisar clicar "Abrir pasta" toda vez
- Qualquer arquivo adicionado/removido/alterado na pasta reflete **automaticamente** na lista

**Estrutura da lista:**
- Colunas: ☐ (caixinha) | Nome | Modificado | Tamanho
- Caixinha marcada + barra verde na linha = programa no escopo
- Arquivo novo que entrar na pasta: **entra desmarcado**

**Recursos do painel:**
- Campo de busca visível no cabeçalho → **filtra** a lista
- Digitar letras sem clicar no campo → **pula** para o arquivo (tipo-ahead, estilo Explorer) — coexiste com a busca, não conflita
- Destaque visual quando este painel está em foco
- Botão "Voltar ao topo" (para pastas com muitos arquivos)
- Densidade compacta em 1280px

**O que NÃO existe mais:**
- Botão "+ Adicionar" — removido (espelho ao vivo substitui)
- Botão "Aplicar aos marcados" — removido

**Comportamento de sincronia (simular no HTML com botão de demonstração):**
- Arquivo marcado que sai da pasta → desmarcado, some da lista, contador cai, aviso discreto: *"1 programa marcado saiu da pasta"*
- Se a alteração ficar sem programa → vira órfã (âmbar, bloqueia Executar)
- Pasta inacessível → faixa de erro "Pasta indisponível — verifique a conexão" + botão "Tentar de novo" (sem apagar a seleção)

**Estados do painel:**
| Situação | O que aparece |
|----------|--------------|
| Pasta não configurada | Botão "Escolher pasta" |
| Pasta vazia | Texto "Nenhum programa nesta pasta" |
| Pasta inacessível | Faixa de erro + botão "Tentar de novo" |
| Muitos arquivos | Botão "Voltar ao topo" |

---

### 4.4 Rodapé / barra de ação

- **Contador de escopo:** "N marcados · N alterações" (fonte mono grande)
- **Botão "Executar alteração"** (laranja #E85D04)
  - Quando desabilitado: aparece texto ao lado explicando **o motivo** ("falta marcar 1 programa", "alteração 2 sem programas", "nome repetido na alteração 3")

**Ao clicar "Executar alteração":**
- Abre janela de revisão (modal)
- Modal mostra a contagem real do impacto (varredura)
- O botão de **gravar fica separado e destacado** dentro do modal
- Exige **clique deliberado** para gravar (barreira consciente — o app grava sem backup)
- Depois de gravar: aviso com opção "Desfazer"

---

## 5. TELA EDITOR (esqueleto)

Mostrar o suficiente para travar:
- Barra de busca compacta: campo + contador "3/12" + setas ‹ › + botão "Substituir" + botão "Substituir todos"
- "Inserir bloco" em área separada (não junto da busca)
- Área de aviso com altura fixa (não empurra o layout quando vazia)
- **Botão "Salvar" em barra própria colada acima da caixa de texto** (não no cabeçalho)
- Caixa de texto do editor (área principal)

---

## 6. TELA CÓDIGOS (esqueleto)

Mostrar:
- **Seção "Códigos"** — lista de códigos simples com botão Editar por linha
- **Seção "Blocos"** — lista de blocos de código com botão Editar por linha
- Campo de busca/filtro

---

## 7. TELA HISTÓRICO (esqueleto)

Estrutura básica — lista de operações passadas com data/hora. Sem detalhe adicional nesta fase.

---

## 8. TELA VERIFICAR (esqueleto)

Mostrar:
- Campo para adicionar códigos a checar (chips/etiquetas — ex: M09, G28)
- Botão "Verificar"
- Tabela de resultado: código × programa (colunas: Código | Arquivo | Presente/Ausente | Quantidade)
- O escopo é o mesmo da seleção do Lote (estado compartilhado)

---

## 9. VOCABULÁRIO OBRIGATÓRIO

| Usar | Não usar |
|------|----------|
| alteração | edição (só na tela Editor) |
| Adicionar alteração | Adicionar ao lote |
| Executar alteração | Conferir lote / Publicar lote |
| Remover alteração | Deletar edição |
| alteração órfã | edição sem programa |
| Configurar alterações | — |
| Selecionar programas | — |
| Revisar e executar | — |

---

## 10. ACESSIBILIDADE (não ignorar)

- **Cor nunca é o único sinal:** seleção = caixinha marcada (+ barra verde de apoio). Alteração órfã = ícone ⚠ + texto + 2 botões (não só cor âmbar)
- **Botão desabilitado:** sempre com texto visível ao lado explicando o motivo (não só tooltip)
- **Foco visível** em todos os controles
- **Ordem de tabulação lógica:** gaveta → stepper → compositor → programas → rodapé
- **Atalhos de teclado:** Espaço marca/desmarca, Ctrl+1..5 nas telas, Del remove alteração, Ctrl+B abre/fecha gaveta

---

## 11. RESPONSIVIDADE

Alvo: **1280px a 1920px**

Em 1280px:
- Stepper vira faixa fina (textos menores)
- Densidade compacta nas listas
- Rodapé fixo na base
- Splitter com posição padrão favorecendo a coluna esquerda

---

## 12. CRITÉRIOS DE APROVAÇÃO NO GATE

O Mestre vai abrir o HTML e verificar:

1. ☐ As 5 telas estão navegáveis pelo menu
2. ☐ O menu é uma gaveta (some e aparece, empurrando o conteúdo)
3. ☐ Ctrl+B abre/fecha a gaveta
4. ☐ O Lote tem stepper em cinza (nunca laranja)
5. ☐ O compositor tem exatamente 4 abas com os nomes corretos
6. ☐ A divisória entre as colunas é arrastável
7. ☐ Duplo-clique na divisória reseta a proporção
8. ☐ O painel de Programas tem caixinhas e o contador de escopo funciona
9. ☐ Existe um botão de demonstração do espelho ao vivo (arquivo entrando/saindo)
10. ☐ Alteração órfã aparece em âmbar com ⚠ e 2 botões inline
11. ☐ O botão "Executar alteração" é laranja e fica no rodapé
12. ☐ Quando desabilitado, o motivo aparece ao lado do botão
13. ☐ Clicar "Executar alteração" abre o modal com barreira consciente (botão de gravar separado)
14. ☐ O vocabulário "alteração" está em todos os rótulos (sem "edição" fora do Editor)
15. ☐ Design system correto: tema claro, IBM Plex, laranja só no "Executar alteração"
16. ☐ Tela Verificar existe com chips e tabela de relatório

---

## 13. COMO IMPLEMENTAR NO HTML

| Elemento | Técnica |
|----------|---------|
| Troca de telas | Classe no `body` + seções com `display:none/block` (espelha QStackedWidget) |
| Gaveta | Classe no `body` + transição CSS de largura + JS para Ctrl+B + localStorage |
| Divisória arrastável | JS ajustando `flex-basis` das colunas + listener de mousemove |
| Duplo-clique na divisória | JS `dblclick` reseta `flex-basis` |
| Seleção por caixinha | `<input type="checkbox">` + JS derivando contador de escopo |
| Demonstração espelho ao vivo | Botão "simular" + JS que adiciona/remove item da lista |
| Autocomplete de código | `<datalist>` ou `<input>` com lista filtrada por JS |
| Responsividade 1280px | `@media (max-width: 1280px)` |

---

## 14. O QUE NÃO FAZER NESTA FASE

- Não alterar nenhum arquivo `.py`
- Não atualizar as specs de comportamento do app (`openspec/specs/`)
- Não atualizar `test_ui_smoke.py`
- Não implementar o espelho ao vivo real (file watcher) — só simular
- Não detalhar as telas Editor/Códigos/Histórico/Verificar além do esqueleto (isso é das changes C2–C7)
- Não implementar export na tela Verificar
