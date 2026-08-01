# Decisões da sessão — desempenho com pasta grande (01/08/2026)

> Registro do que foi decidido nesta sessão sobre o painel do FlowNC (não é plano de execução —
> isso mora em `docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md`). Cada item diz **o que muda**,
> **por quê** e **o status** (já feito ou ainda pendente).

---

## 1. Sai — funções que deixam de existir

### 1.1 Gaveta de importação — **feito**
Hoje: clicar em "Adicionar programas" abria um painel lateral próprio do FlowNC, com busca, lista
de arquivos da pasta e botão "Selecionar visíveis" — uma segunda tela só pra escolher os arquivos.

Passa a ser: o mesmo clique abre direto o **seletor de arquivos do próprio Windows** (o mesmo que
qualquer programa usa). O usuário escolhe os arquivos lá e eles já entram na área de trabalho —
sem tela intermediária do FlowNC.

Motivo: a gaveta duplicava o que o Windows já faz de graça (busca, ordenar, multi-seleção) e era a
causa principal da lentidão com pastas de 2000+ arquivos.

### 1.2 "Verificador em Lote" (tela separada) — **pendente**
Hoje: existe uma tela própria que confere se determinados códigos aparecem ou não nos programas
marcados, fora do fluxo normal de edição.

Passa a ser: essa tela sai do sistema. A conferência de código continua existindo, mas só dentro do
fluxo normal — quando o usuário faz "Conferir" antes de "Executar" uma edição.

Decisão já tomada pelo Mestre (registrada no início do plano).

### 1.3 "Desfazer última gravação" — **pendente**
Já não funcionava — ao clicar, o sistema só respondia "ainda não disponível". Vai ser removido do
código. Ninguém perde uma função que já funcionava, porque ela nunca funcionou.

### 1.4 Verificação interna ("ping") — **pendente**
Botão/chamada só de diagnóstico interno, sem qualquer tela ou botão visível pro usuário. Sai sem
efeito nenhum no uso do painel.

---

## 2. Muda — o que continua existindo, mas de outro jeito

### 2.1 Adicionar programas — **feito**
- O botão "Adicionar Programas ao Editor" (área vazia), o botão "Adicionar programas" da barra de
  ferramentas e a aba correspondente no trilho lateral continuam nos mesmos lugares, com o mesmo
  nome. Só o que acontece ao clicar mudou (abrem o seletor do Windows, não mais a gaveta).
- O texto da área vazia mudou: em vez de falar em "pasta-fonte", agora diz "Adicione os programas
  CNC que quer editar em lote."

### 2.2 Botão "pasta lembrada" — **feito**
O botão que antes reabria a gaveta com a última pasta (sem precisar escolher de novo) continua no
mesmo lugar — mas agora recarrega os programas da última pasta usada **direto**, sem abrir diálogo
nenhum. Se essa pasta não existir mais no disco, cai automaticamente para o seletor normal do
Windows (não trava nem dá erro).

### 2.3 Detectar edição feita por fora do FlowNC (bloco de notas, etc.) — **feito**
Hoje o sistema confere a pasta inteira a cada 2 segundos, sem parar — o que é o motivo da pasta
grande travar o app.

Passa a ser: o sistema só confere os arquivos que **já estão na área de trabalho** (não a pasta
inteira), a cada 5 segundos com a janela em foco, ou a cada 30 segundos com a janela minimizada/sem
foco. Uma edição ou remoção externa continua aparecendo sozinha na tela — só um pouco mais devagar
que antes (era até 2s, agora até 5s ou 30s) — em troca de o app não travar mais com pastas grandes.

### 2.4 Criar uma edição sobre a pasta inteira (2000+ arquivos) — **pendente**
Hoje: ao marcar 2000 programas e montar uma substituição, a primeira vez trava a janela por até
30-40 segundos.

Passa a ser: essa leitura vai rodar em paralelo (várias partes ao mesmo tempo), com meta de cair
pra até 5 segundos. Ainda em execução — número final só sai depois de implementado.

### 2.5 Lista de programas na área de trabalho — **pendente**
Hoje: rolar ou marcar caixinhas numa lista de 2000 programas fica pesado, porque o sistema desenha
a lista inteira de novo a cada clique.

Passa a ser: o sistema passa a desenhar só as linhas que aparecem na tela (as de cima e de baixo
não são tocadas até o usuário rolar até elas). O usuário não percebe diferença nenhuma olhando —
só sente que fica mais rápido de usar com muitos arquivos.

---

## 3. Sai — tipos de edição do formulário de criar/editar (pendente)

Hoje o formulário de montar uma edição em lote tem 4 abas: **Substituir**, **Inserir**, **Renomear**
e **Remover**.

Decisão do Mestre: só **Substituir** continua. As abas Inserir, Renomear e Remover somem do
formulário — o usuário deixa de conseguir montar esses 3 tipos de edição em lote.

**Importante — não confundir com o Editor 2D:** essa remoção é só do formulário de criar uma edição
que se aplica a vários programas de uma vez (o painel de cima da tela "Edições em Lote"). O
"Inserir bloco" que existe dentro do **Editor 2D** (ao abrir um programa individual pra editar o
código diretamente) é uma função diferente e **continua existindo**.

Ainda pendente de implementar — quando for feito, os programas que já tiverem uma edição desses 3
tipos salva de antes precisam continuar abrindo sem quebrar (é uma decisão de produto separada, a
tomar na hora: migrar, ignorar ou avisar o usuário).

---

## 4. Fica igual (sem mudança nenhuma)

- Editor 2D individual (abrir um programa, editar o código, salvar/desfazer, atalhos, realce de
  sintaxe) — nada muda.
- Fluxo de Conferir → Publicar (gravação real no disco) — nada muda no comportamento visível.
- Renomear programa (mudar o nome do arquivo no disco) — isso é outra função, não tem relação com
  o item 3 acima, e não muda.
- Biblioteca de códigos, seletor de máquina, modelos salvos — nada muda.

Também existem ajustes só internos (cache de arquivo, pequenas correções de performance, ordem de
inicialização do app) que **não mudam nada que o usuário vê ou pode fazer** — por isso não entraram
nesta lista.

---

## 5. Resumo do que falta decidir/fazer

| Item | Feito? |
|---|---|
| Gaveta → seletor nativo | ✅ |
| Botão "pasta lembrada" sem reabrir diálogo | ✅ |
| Detecção de edição externa mais leve (5s/30s) | ✅ |
| Criar edição em pasta de 2000 mais rápido (paralelo) | pendente |
| Lista da área de trabalho mais leve pra rolar/marcar | pendente |
| Remover tela "Verificador em Lote" | pendente |
| Remover "Desfazer última gravação" (já não funcionava) | pendente |
| Deixar só "Substituir" no formulário (tirar Inserir/Renomear/Remover) | pendente |
