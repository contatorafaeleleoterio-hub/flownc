# Brief de Refinamento — Painel de Edições em Lote (FlowNC)

> **Para uso com Claude Design ou qualquer agente de refinamento visual.**
> Todas as informações aqui vêm exclusivamente dos documentos canônicos listados no rodapé.
> Onde houver conflito entre fontes, `CONTEXTO-FLOWNC.md` prevalece.
> Criado em: 2026-06-24

---

## 1. Produto

O **FlowNC** é um aplicativo **desktop Windows, offline**, para **verificação, estabilização e edição em lote de programas CNC**. Analisa múltiplos programas ao mesmo tempo, executa substituições em massa, inserção e remoção de comandos, e garante que os programas fiquem consistentes e prontos para envio às máquinas CNC.

**Problema que resolve:** eliminar o processo manual de abrir arquivo por arquivo no Bloco de Notas para editar, conferir e padronizar programas CNC — tarefa repetitiva, demorada e sujeita a erro humano grave (programa errado enviado à máquina = quebra de ferramenta, colisão, parada de produção).

**Primeira e única entrega em foco:** Preparação e verificação de programas (Prioridades 1 e 2 da tabela de desafios). Funções futuras (calculadoras, tabelas ISO, central técnica) aparecem **somente como itens desabilitados no menu** ("disponível em breve") — sem tela, sem lógica, sem especificação.

**Gravação:** atômica + dupla SHA-256, sem backup no app. A fonte de verdade é o PC dos programadores.

---

## 2. Usuário

**Perfil:** operador CNC · preparador de máquinas CNC · programador CNC.

**Ambiente:** chão de fábrica e usinagens. Ambiente com ruído, pressão de tempo, múltiplas tarefas simultâneas. O operador pode estar no meio de outra tarefa quando precisar usar o sistema.

**Familiaridade com software:** geralmente **não-técnico em informática**. Usa o computador como ferramenta de suporte à produção, não como ambiente de trabalho primário. Idioma exclusivo: **português do Brasil**.

**Contexto físico de uso:** PC na área de produção (não escritório), tela desktop padrão, uso com teclado e mouse. O sistema fica aberto durante o trabalho; o operador acessa o FlowNC rapidamente entre etapas do processo. Volume típico: dezenas a centenas de programas por lote; tarefas repetidas diversas vezes ao dia.

**Quem compra:** donos de empresas de usinagem, gestores industriais, gerentes de produção — eles sofrem o impacto financeiro do retrabalho e das paradas.

---

## 3. Painel a refinar

**Nome:** Painel de Edições em Lote (WSD v2.0) — tela principal do app, a que abre por padrão.

**Arquivo mockup:** `mockups/FlowNC_painel_final_aprovado.html`

**Princípio central aprovado:** foco no **programa**, não na alteração. Cada edição é anexada ao próprio programa e aparece como **chip na linha dele** (não numa lista separada). O usuário olha para o programa e enxerga imediatamente tudo que vai acontecer com ele.

### Estrutura de 3 zonas (+ menu e rodapé)

| Zona | Posição | Papel |
|------|---------|-------|
| Menu lateral | Esquerda | Navegação global (gaveta `sbnav__*` do DS). Retrátil; estado lembrado. |
| Editor de Lote | Topo central | Monta a edição ativa. 4 abas fixas (segmented control). Botão "Adicionar edição aos arquivos" em linha própria, alinhado à esquerda, abaixo dos campos. |
| Área de Trabalho | Centro-inferior | Lista densa de linha única. Cada linha = checkbox + nome mono + chips + modificado + tamanho + lápis. Contador de seleção no cabeçalho. FAB "Adicionar Programas ao Editor" fixo no canto inferior-direito. |
| Painel direito | Direita (recolhido) | ~½ da tela (`clamp(560px,50vw,980px)`). Dois modos mutuamente exclusivos: (a) Editar G-code; (b) Importar pasta. |
| Barra de resumo | Rodapé (largura total) | Contagens reais + botão "Abrir no Verificador" + botão "Executar". |

### Fluxo de configuração aprovado: **configurar → selecionar → executar**

1. Importar programas via FAB → painel direito em modo Importar → pasta lembrada → marca programas → adiciona à área de trabalho.
2. Selecionar programas por checkbox.
3. Montar edição no Editor de Lote (aba ativa).
4. Clicar "Adicionar edição aos arquivos" → edição vira chip nas linhas marcadas.
5. Conferir chips, expandir detalhes inline, ajustar via lápis (painel direito - modo editar).
6. Executar → confirmação → grava → relatório por programa.

### Componentes principais confirmados

- **Chips de ação** (`.chip-action`): ícone + palavra da ação — *Substituir · Inserir · Renomear · Remover*. Até 2 visíveis; a partir de 3, colapsa para `+N`. Chip âmbar para conflito.
- **Gaveta de detalhe inline** (`.exprow-expand`): recuada, fundo próprio, barra de acento à esquerda na cor da operação, mini-cabeçalho com botão Fechar. Mostra de→para + ✕ para desfazer.
- **Tabela Explorer densa**: linha única por programa, sem caminho por linha (pasta aparece uma vez no topo).
- **Editor de Lote com abas segmented**: Substituir (de→para) · Inserir (bloco + posição) · Renomear (prefixo + nº auto-incremental) · Remover (código exato ou endereço com valor variável).
- **Realce de sintaxe G-code**: G-codes = azul `var(--info)`, M-codes = laranja `var(--accent)`, coordenadas X/Y/Z = verde `var(--ok)`, parâmetros F/S/T = dourado `var(--warn)`, comentários = cinza `var(--tx-3)` em itálico.

---

## 4. Restrições inegociáveis

### Paleta (tokens reais — não inventar cor fora destes)

| Papel | Token | Hex (tema claro) |
|-------|-------|-----------------|
| Ação primária | `--accent` | `#E85D04` |
| Ação (hover) | `--accent-hv` | `#CF5204` |
| Ação (dark) | `--accent` | `#F26511` |
| Texto sobre ação | `--on-accent` | `#21130A` |
| Marca / estrutura | `--brand-blue` | `#2E6BE6` |
| Foco (anel) | `--ring` | `rgba(46,107,230,.45)` |
| Fundo geral | `--bg` | `#F4F6FB` |
| Superfície | `--surface` | `#FFFFFF` |
| Faixa de zona | `--zone` | `#E6EBF3` |
| Borda padrão | `--border` | `#C5CFDD` |
| Borda forte | `--border-strong` | `#94A2B8` |
| Texto primário | `--tx-1` | `#18212E` |
| Texto secundário | `--tx-2` | `#4A5A70` |
| Texto terciário | `--tx-3` | `#647289` |
| Sucesso | `--ok` | `#1A7A3C` |
| Atenção / conflito | `--warn` | `#97670A` |
| Erro | `--err` | `#C0271E` |
| Info | `--info` | `#1D5BD6` |

**Regra absoluta:** laranja = única cor de ação. Nunca usar laranja para alerta. Nunca usar branco sobre laranja (usar `--on-accent #21130A`). Estados críticos lidos por forma + texto/ícone, não só por cor.

### Tipografia

- **IBM Plex Sans** — interface, rótulos, textos.
- **IBM Plex Mono** — nomes de programa (ex: `O2500`), códigos G-code, números técnicos.
- Máximo de **3 a 4 tamanhos** no app inteiro.

### Padrão ISA-101 (aplicado ao FlowNC)

- **Relevância sobre detalhe:** mostrar só o que o operador precisa para decidir, nada além.
- **Fundo neutro, cor reservada para anomalia:** em operação normal, a tela é visualmente "quieta". Laranja aparece apenas em ação; âmbar apenas em conflito; vermelho apenas em erro bloqueante.
- **Hierarquia overview → detalhe:** panorama dos programas primeiro; mergulho no detalhe (chip expandido, painel direito) só por escolha do operador.
- **Design baseado em tarefa:** organização pela ação do operador, não pela estrutura técnica do sistema.

### Regras do Design System que NÃO podem ser violadas

- Sem roxo; sem glow aleatório; sem sombra pesada não prevista no DS; sem glifos decorativos; sem raios inconsistentes; sem brilho 3D de marketing dentro do app.
- Logomarca = ativo oficial fiel de `flownc/assets/brand/logo_flownc.png` — **nunca recriar/redesenhar/aproximar por IA ou CSS**.
- Espaçamento apenas da escala oficial: `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64` px.
- Raios apenas: `2 · 4 · 8 · 14 · pill`.
- Alturas: CTA `56px` · botão padrão `44px` · fantasma compacto `34px` · campo `40px`.

---

## 5. Fluxo de interação aprovado

### Fluxo principal (WSD v2.0)

```
[Estado vazio] → FAB "Adicionar Programas ao Editor"
      ↓
[Painel direito: Importar pasta]
  pasta lembrada → marca programas → "Adicionar à área de trabalho"
      ↓
[Área de trabalho: fila estática de programas]
  checkbox individual ou "selecionar tudo"
      ↓
[Editor de Lote — topo]
  aba Substituir → (de: G54 · para: G55)
  aba Inserir → (bloco de texto + posição)
  aba Renomear → (prefixo + nº auto-incremental + prévia antes de executar)
  aba Remover → (código exato OU endereço com valor variável, ex: S)
      ↓
["Adicionar edição aos arquivos"] — habilitado só com ≥1 marcado
      ↓
[Chips planejados nas linhas dos programas marcados]
  chip âmbar = conflito (ex: G54 não encontrado)
  chip clicável → gaveta inline de detalhe → de→para + ✕
      ↓
[Lápis na linha] → painel direito em modo Editar G-code
  visualização realçada + busca + substituir pontual + Salvar imediato
      ↓
[Barra de resumo: N programas · N edições · N avisos]
  → "Abrir no Verificador" (tela própria, menu)
  → "Executar"
      ↓
[Diálogo de confirmação: N programas · N alterações · N avisos]
  → Confirmar → grava (sobrescreve original, atômica + SHA-256)
      ↓
[Relatório por programa: sucesso / erro]
  chips → estado "aplicado"
```

### Verificação (tela própria, não embutida no Executar)

- Capacidade dedicada no menu.
- Pode receber a fila atual via botão "Abrir no Verificador" (na barra de resumo).
- Gera relatório **código × programa** antes de publicar.
- Se não houver fila, mostra estado vazio com CTA de importar.

### Microinterações confirmadas

- Botão "Adicionar edição": desabilitado quando nada marcado; tooltip de dica no estado desabilitado.
- Chip: hover sutil; clique abre/fecha gaveta inline; ✕ remove a edição planejada e atualiza contador.
- Linha de programa: estado `(sem edições)` em cinza; aviso âmbar ao lado dos chips; erro bloqueante usa tratamento de erro do DS.
- Painel direito: slide-in da direita ~150–200ms ease-out; overlay com leve escurecimento; fecha sem perder edições montadas.
- Renomear em lote: **tudo-ou-nada** — valida o lote inteiro antes de mover qualquer arquivo.
- Remover com valor variável: endereço `S` remove a palavra completa (`S2000`, `S1500`, etc.); mostra prévia por programa.
- Salvar no painel direito (edição manual): grava imediatamente, feedback claro; não cria chip pendente.
- Após Executar: chips viram "aplicado"; painel direito reaberto mostra o código já atualizado.

---

## 6. Critérios de avaliação para o refino (em ordem de prioridade)

1. **Menor risco de erro operacional** — o operador nunca pode aplicar uma edição a um programa errado sem perceber. A seleção por checkbox deve ser explícita e visível. "Adicionar edição" desabilitado sem seleção é inegociável.

2. **Leitura imediata do próximo passo** — em qualquer estado do painel (vazio, importado, com chips, com conflito), o operador sabe o que fazer sem treinamento. Estado vazio orienta ativamente com CTA central.

3. **Estado do sistema sempre visível** — a barra de resumo deve mostrar contagens coerentes e reais com o que está na fila. Chips pendentes vs. aplicados devem ser distintos. Processamento/conclusão/erro sempre comunicados.

4. **Preview obrigatório antes de executar** — o diálogo de confirmação mostra N programas, N alterações e N avisos antes de qualquer gravação. Conflitos âmbar não bloqueiam Executar mas aparecem no diálogo.

5. **Densidade e escaneabilidade** — a fila de programas deve suportar lotes grandes (dezenas a centenas de arquivos) com rolagem vertical fluida. Linha única por programa, chips colapsados a partir de 3, colunas Modificado/Tamanho ocultáveis em telas estreitas.

6. **Confirmação proporcional ao risco** — Executar pede confirmação explícita (uma só). Ações reversíveis (marcar checkbox, adicionar chip, expandir detalhe) não pedem confirmação. Excesso de confirmação vira ruído que o operador aprende a ignorar.

7. **Consistência semântica de cor** — laranja *apenas* para ação (botão Executar, botão "Adicionar edição", chip habilitado); âmbar *apenas* para conflito/atenção; vermelho *apenas* para erro bloqueante. Nunca misturar papéis.

8. **Suporte ao operador experiente sem prejudicar o iniciante** — chips colapsados não escondem aviso âmbar; detalhe inline é acessível mas não obrigatório; estado vazio é orientador mas não infantilizante.

---

## 7. O que NÃO mudar

Decisões firmadas em `§13` do CONTEXTO-FLOWNC.md e regras do `§16` — travadas, não reabrir:

- **Renomear** muda apenas o **nome do arquivo no disco** (extensão preservada, conteúdo intocado), 1 por vez, com prefixo + número que incrementa sozinho. Nomes repetidos bloqueiam a publicação.
- **Sem backup no app.** A fonte de verdade é o PC dos programadores. Gravação segura = atômica + SHA-256 duplo.
- **Remover = trocar por vazio**, sempre por escolha explícita; linhas que ficam vazias são apagadas. Nunca remover silenciosamente.
- **Borda CNC:** `M8` não casa em `M80` nem em `T1.0`. Esta regra do motor **não pode ser violada nem contornada pela UI**.
- **Conferir ≠ Publicar (Executar):** Executar grava; nada antes do Executar toca o arquivo (incluindo adicionar chips).
- **Edições rodam em cadeia, na ordem do lote** — o motor não permite reordenar silenciosamente.
- **Verificação = tela/capacidade dedicada** (item de menu próprio, não embutida no Executar).
- **Funções futuras** aparecem no menu como itens visíveis porém desabilitados ("disponível em breve"). Sem tela, sem lógica, sem parâmetro.
- **Logomarca** = ativo oficial de `flownc/assets/brand/`. Proibido recriar, redesenhar, aproximar ou vetorizar por IA ou CSS.
- **Não usar painel/tela/protótipo anterior como base.** O único contrato visual é o design system (`docs/_canonico/design-system.html`).
- **Não criar UI no app sem que o desenho exista antes no design system / proposta de design.**

---

## 8. Entrega esperada do Claude Design

O refinamento deve seguir esta sequência com parada obrigatória para aprovação do Mestre ao fim de cada etapa:

1. **Critique por critério** — avaliar o mockup atual (`mockups/FlowNC_painel_final_aprovado.html`) contra os 8 critérios do §6, apontando o que passa e o que falha, com evidência visual (elemento + problema + critério violado). Não propor solução ainda — apenas diagnosticar.

2. **Aprovação do Mestre** — o diagnóstico é apresentado; o Mestre confirma quais itens são reais e define prioridade de correção. Nenhuma alteração começa antes desta aprovação.

3. **Refinamento visual** — aplicar as correções aprovadas no mockup HTML (`mockups/FlowNC_painel_final_aprovado.html`), respeitando os tokens do design system e as restrições do §4. Cada alteração deve mapear para um critério do §6 ou para uma decisão do §3 do PAINEL-LOTE-WSD-v2.md.

4. **Spec de estados dos componentes** — ao fim do refinamento, documentar os estados obrigatórios de cada componente novo ou alterado: normal, hover, ativo, desabilitado, erro, vazio. Atualizar o documento canônico `docs/_canonico/PAINEL-LOTE-WSD-v2.md` para refletir qualquer mudança de interação (regra de espelho mockup ↔ doc).

**Estados mínimos que o mockup final deve demonstrar** (já definidos no §3.15 do PAINEL-LOTE-WSD-v2.md):
- Estado vazio sem programas.
- Fila importada com exemplos `O2500`, `O2501`, `O2502`, `O2503`.
- Nada selecionado (botão "Adicionar edição" desabilitado).
- Seleção ativa (botão habilitado + dica dinâmica).
- Chip planejado.
- Chip expandido inline (gaveta de detalhe).
- Conflito âmbar.
- Erro bloqueante.
- Confirmação de Executar.
- Relatório final.

---

*Fontes usadas para compor este brief (lidos na íntegra, nesta ordem):*
1. `docs/_canonico/CONTEXTO-FLOWNC.md` — fonte de verdade única
2. `docs/_canonico/DESIGN-SYSTEM.md` — contrato visual (derivado do HTML)
3. `docs/_canonico/PAINEL-LOTE-WSD-v2.md` — canônico descritivo do painel WSD v2.0
4. `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md` — doc mestre de execução da descoberta
5. `docs/_canonico/guia-design-painel-industrial.md` — metodologia ISA-101 / HMI industrial

