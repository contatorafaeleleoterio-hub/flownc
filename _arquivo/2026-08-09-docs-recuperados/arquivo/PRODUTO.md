# Produto

## Direção atual

FlowNC é uma ferramenta para preparar lotes de programas CNC com segurança operacional. O fluxo é orientado por códigos e regras (origem → destino), complementado por um editor integrado por arquivo para ajustes manuais pontuais — não por edição dispersa arquivo a arquivo.

## Núcleo da dinâmica (tela Lote)

1. Carregar os programas NC (botão ou arrastar-e-soltar) e **marcar** os que vão receber as edições.
2. No compositor, montar a edição numa das **três abas**: "Trocar código" (origem → destino, ou remover), "➕ Inserir bloco" ou "✎ Renomear programa" (1 por vez, auto-incremento); mandar ao lote com `+ Adicionar ao lote`.
3. Empilhar quantas edições precisar — cada uma vira um **cartão numerado** (com editar/duplicar/excluir; renomear só tem editar/excluir); conflitos (mesma origem, ou nome final repetido) aparecem em âmbar.
4. **Conferir lote →**: o modal mostra os **números reais** (o que muda, onde, quantas vezes, quantos serão renomeados) — nada é gravado; nome repetido bloqueia publicar.
5. **Publicar:** gravação **in-place na pasta original (sem backup)** → dupla conferência SHA-256 → renomeação em duas fases, com barra de progresso e resumo final.

Para ajustes pontuais fora das regras, o operador abre o **editor por arquivo** (`✎ Abrir` ou a tela Editor): localizador com **contagem automática**, navegação i/N, substituir todos / um a um, inserir bloco e salvamento direto (com Desfazer).

## Princípios de produto

- Segurança **sem backup**: a publicação grava in-place de forma atômica + dupla conferência SHA-256 (o arquivo nunca fica parcial); a fonte de verdade dos originais é o PC do programador. O editor por arquivo salva direto, com Desfazer.
- O operador precisa entender o impacto antes de executar.
- Regras de substituição são operações explícitas; remoção é substituição-por-vazio (a ação separada `Retirar` foi descartada).
- Conflitos e zero-ocorrências precisam aparecer como feedback útil, não como surpresa tardia.

## Interface vigente

O mockup vigente e **único válido** é `docs/_canonico/FlowNC_painel_final_aprovado.html` (o v4 aprovado). A descrição detalhada de telas, fluxos e regras está em `docs/CONTEXTO-IA.md` (fonte central). O v4 organiza o app em **4 telas fixas num rail**:

- **Lote** (principal): Programas + Lote de edições (compositor com **três abas**, conferência com números reais, publicação in-place segura);
- **Editor:** ajustes finos por arquivo, com contagem automática;
- **Códigos:** biblioteca código + descrição que alimenta todos os dropdowns;
- **Histórico:** registro das publicações (sem backup nem "restaurar").

## Layout

Rail (barra lateral escura) + topo global enxuto (marca + 🛈 Anotações) + área da tela ativa. O v2 (2 colunas dinâmicas) e o conceito de 3 colunas estão **descartados** — só histórico em `_descarte/`, nunca referência de implementação.
