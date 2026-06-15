# GUIA DE USO — FlowNC

> Guia passo a passo para corrigir, padronizar e renomear programas CNC em lote,
> com segurança. **O FlowNC grava direto na pasta de origem (in-place), sem cópia
> de backup** — a segurança vem da **conferência antes de gravar** + **gravação
> atômica com dupla verificação SHA-256** (o arquivo nunca fica pela metade). A
> fonte de verdade dos seus originais é o próprio PC.

---

## 0. Antes de começar (1 minuto)

1. A pasta `FlowNC` (no pen drive ou no PC) tem, lado a lado:
   - `FlowNC.exe`        ← o programa
   - pasta `_internal`   ← as "tripas" (não precisa abrir)
   - pasta `data`        ← biblioteca de códigos e configurações
2. Dê **dois cliques** em `FlowNC.exe`. A janela abre direto, sem instalar nada.
3. Se o Windows mostrar "SmartScreen": **"Mais informações" → "Executar assim mesmo"**.
   É falso positivo (o programa não é assinado, mas é seguro e 100% offline).

A janela tem uma **barra lateral (rail)** à esquerda com 4 lugares:
**Lote · Editor · Códigos · Histórico**. Você passa quase todo o tempo no **Lote**.

---

## 1. Tela LOTE — o fluxo principal, em 5 passos

A tela Lote tem duas colunas: **Programas** (esquerda) e **Editar Lote** (direita).

### Passo 1 — Carregar os programas
Na coluna **Programas**, clique no botão azul **"+ Adicionar"** (ou **arraste e solte**
os arquivos `.nc` na lista). Aceita qualquer arquivo de texto, inclusive Fanuc sem
extensão (no seletor, use o filtro "Todos os arquivos").

### Passo 2 — Marcar quais programas vão receber a edição
Clique em cima de um programa para **marcar/desmarcar** (a linha marcada fica
destacada). Só os marcados recebem a edição. O cabeçalho tem **Marcar todos** e
**Desmarcar**.

### Passo 3 — Montar a edição (3 abas no compositor)
Na coluna direita, o compositor tem **três abas**:

- **Trocar código:** escolha o **código de origem** e o **trocar por** (dropdowns
  pesquisáveis, com "★ Frequentes"). Para apagar um código, escolha **"✕ Remover
  (sem código)"** no destino. Clique **"+ Adicionar ao lote"**.
- **➕ Inserir bloco:** digite o bloco (uma instrução por linha), escolha a posição
  ("abaixo da 1ª ocorrência de um código" — recomendado — ou "abaixo da linha Nº").
  A **prévia** mostra como ficaria no primeiro programa marcado.
- **✎ Renomear programa:** muda o **nome do arquivo** (a extensão é preservada).
  É **1 programa por vez**: defina um **prefixo** (opcional) e o **número inicial**,
  marque **1** programa, confira o novo nome e clique **"+ Adicionar ao lote"**. O
  número **sobe sozinho** e o programa **sai da seleção** — é só repetir para o próximo.

Cada edição adicionada vira um **cartão numerado** na lista (com editar / duplicar /
excluir; o de renomear tem só editar e excluir). **Conflitos** aparecem em âmbar:
duas trocas no mesmo código, ou dois renomes com o mesmo nome final.

### Passo 4 — Conferir (preview obrigatório, nada é gravado)
Clique no botão laranja **"CONFERIR LOTE →"**. Abre o modal **"Conferência do lote —
números reais"** que **varre os arquivos de verdade** e mostra:
- o total de alterações e em quantos programas;
- um cartão por edição, com a contagem e um **exemplo real** (linha antiga → nova);
- **"N programas serão renomeados"**, quando houver renomeações.

Se houver **nome de renomeação repetido** (ou colisão com um arquivo que já existe na
pasta), o botão de publicar fica **bloqueado** — corrija os nomes e confira de novo.

### Passo 5 — Publicar
Clique em **"Publicar — …"**. Abre a barra de progresso (**gravação atômica →
conferência dupla SHA-256 → renomeação**). Ao concluir: **"Publicado ✓"** com o
resumo (trocas, blocos, renomeados) e os botões **"Ver no Histórico"** e
**"OK — novo lote"**.

> **Importante:** o FlowNC grava **direto na pasta de origem, sem backup**. Não há
> "desfazer" depois de publicar o lote. Por isso o passo 4 (Conferir) é obrigatório —
> é onde você vê exatamente o que vai mudar antes de gravar.

### Salvar / Abrir configuração
No topo do painel "Editar Lote", **"Salvar configuração"** guarda a troca montada no
compositor com um nome (sem os programas), e **"Abrir configuração"** carrega de volta
nos campos para reutilizar.

---

## 2. Tela EDITOR — ajuste fino em um arquivo

Para mexer num programa específico à mão. Abra pela tela Editor ou clique **"✎ Abrir"**
num programa da lista. Tem:
- **Localizar** um código, com **contagem automática** e navegação i/N (setas ↑ ↓);
- **Substituir todos** ou **um a um**;
- **➕ Inserir bloco** com prévia;
- **Salvar** (grava direto na pasta de origem) e **"Salvar como…"** (escolhe extensão,
  codificação e quebra de linha). O Salvar normal **preserva** o formato original.

O editor salva **direto, sem cópia**, mas oferece **"Desfazer"** logo após salvar
(1 clique restaura o conteúdo anterior). O item "Editor" no rail ganha uma **bolinha
laranja** quando há alteração não salva.

---

## 3. Tela CÓDIGOS — a biblioteca

Página com a biblioteca de códigos (**código + descrição**, ex.: `M8 — Liga
refrigeração`). Em **"+ Adicionar código"** você cadastra um código e, opcionalmente,
um **bloco de linhas** — aí ele vira **modelo reutilizável** nos "Inserir bloco".
A biblioteca alimenta **todos os dropdowns** do app.

---

## 4. Tela HISTÓRICO

Uma linha por publicação: **quando**, o resumo (edições, trocas, programas,
renomeações) e qual configuração estava ativa. É só **registro** — o app não guarda
cópia dos originais nem oferece "restaurar".

---

## 5. Perguntas rápidas

**O FlowNC altera meus arquivos originais?**
Sim — ele grava **direto na pasta de origem** (in-place), sem backup. A segurança é a
**Conferência antes de gravar** + **gravação atômica com dupla SHA-256** (o arquivo
nunca fica corrompido/parcial). Mantenha sua própria cópia da pasta se quiser um
seguro extra.

**Posso usar arquivos sem extensão (`O2169`, `O2170`…)?**
Sim. Aceita qualquer arquivo de texto, com ou sem extensão.

**`M8` não vai casar dentro de `M80`?**
Não. O FlowNC usa **borda CNC**: um código só casa quando está isolado — `M8` não
pega em `M80`, nem `T1` em `T1.0`.

**Renomear muda o conteúdo do programa?**
Não. Renomear muda **só o nome do arquivo** no disco; o conteúdo fica intacto. Dois
programas não podem ficar com o mesmo nome (o app bloqueia).

---

## 6. Em caso de problema

Anote: o que você clicou, o que esperava e o que apareceu. Se surgir caixa de erro,
copie o texto dela (há um botão "Mostrar detalhes"). Isso ajuda a corrigir rápido.
