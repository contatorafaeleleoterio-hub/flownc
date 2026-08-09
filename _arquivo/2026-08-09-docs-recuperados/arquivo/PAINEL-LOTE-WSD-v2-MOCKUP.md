# Painel de Edições em Lote — WSD v2.0 — Documento do Mockup (operacional)

> **Documento DERIVADO.** A fonte canônica descritiva (espelho do mockup, com a lógica e a manutenção) é **`docs/_canonico/PAINEL-LOTE-WSD-v2.md`** — leia-o primeiro. Este aqui é o resumo operacional para construir o mockup. Se houver divergência, o canônico prevalece; ao alterar o mockup, atualize **os dois**.
> Contrato visual: `docs/_canonico/design-system.html`. Não há painel anterior a herdar — desenho do zero.

## Princípio central

O foco é **o programa, não a alteração**. As edições não vivem em lista separada — são **anexadas a cada programa** e exibidas como chips na própria linha. Modelo mental: *"vejo o programa e tudo o que vai acontecer com ele."*

## Decisões fechadas

1. **Chips de edição** (antes "badges" S/I/R/X) — chips com **ícone + palavra da ação**, coloridos e consistentes: *Substituir · Inserir · Renomear · Remover*. Linha com muitas edições **colapsa para ícone + contador** (ex: `⚙ 3`) que expande ao clicar. Texto > letra críptica (público não-técnico).
2. **Interação do chip** — clicável, **revelação progressiva**: expande detalhe inline na própria linha (de→para + ✕ para desfazer aquela edição), sem sair da área de trabalho.
3. **Alvo da edição** — só nos programas **marcados via checkbox**. Botão "Adicionar edição aos arquivos" **desabilitado** (com dica) quando nada marcado.
4. **Origem dos programas** — botão **"Adicionar Programas ao Editor"** (FAB fixo no canto inferior-direito da lista; CTA central no estado vazio) abre o **painel direito em modo Importar** com a **pasta lembrada** (seletor nativo do Windows); marca e adiciona à fila **estática**. Pasta mostrada **uma vez no topo**, não por linha. Sem espelho ao vivo.
5. **Edições são planejadas (pending)** — só se materializam ao clicar **"Executar"**. Os chips são o *plano*; o de→para no detalhe inline é a conferência.
6. **Painel direito — dupla função, ~½ da tela** (`clamp(560px,50vw,980px)`): (a) **Editar G-code** — lápis na linha → código no estado atual real (antes = original; depois = atualizado), ajuste pontual manual; (b) **Importar pasta** — FAB → lista os programas da pasta lembrada. Fecha sem perder contexto. Overlay com leve escurecimento.
7. **Abas do Editor de Lote** — **abas fixas (segmented control)**, campos trocam abaixo. Padrão **Substituir**. Botão "Adicionar edição aos arquivos" em **linha própria à esquerda, sob os campos**, com dica dinâmica do nº de marcados.
8. **Executar** — **Confirma → grava → relatório**: diálogo (X programas · Y alterações · Z avisos), grava ao confirmar (sobrescreve o original, como hoje), relatório final por programa; chips viram "aplicado".
9. **Verificação** — **tela/aba própria** no menu (relatório código × programa antes de publicar), não embutida no Executar.
10. **Menu lateral** — comportamento **já definido no design system canônico** (itens + recolhimento). Funções futuras **desabilitadas / "em breve"**. (Desconsiderar "círculo preto".)
11. **Animações** — **sutis e rápidas** (~150-200ms, ease-out, industrial): painel desliza suave, chips com leve fade, abas trocam sem salto.
12. **Conflito/pendência** — **ícone de alerta âmbar + detalhe ao clicar** no chip conflitante; linha permanece calma (destaque forte só para erro bloqueante). Contador de avisos soma na barra de resumo.
13. **Arquivo final** — criar o mockup em **`mockups/FlowNC_painel_final_aprovado.html`**.
14. **Tema padrão** — claro operacional **de alto contraste**, seguindo o `design-system.html`; laranja apenas para ação, azul/slate para estrutura. Paleta neutra aprofundada (fundo `#E8ECF4`, bordas firmes) + token de faixa de zona `--zone` (cabeçalhos/rodapé). Espelhado no DS.
15. **Estados obrigatórios** — vazio; fila com `O2500`, `O2501`, `O2502`, `O2503`; sem seleção; seleção ativa; chip planejado; chip expandido; conflito âmbar; erro bloqueante; confirmação; relatório final.
16. **Contagens** — barra de resumo coerente com a simulação visível; nada de números decorativos sem relação com a fila.
17. **Editar rápido x Editor completo** — painel direito do Lote é compacto, com G-code, buscar código, substituir ocorrência/item e salvar imediato; a tela Editor do menu continua maior e completa.
18. **Salvar no Editar rápido** — grava imediatamente, com feedback; não vira chip pendente.
19. **Pós-execução** — confirmação → gravação → relatório; chips viram **Aplicado** e permanecem como registro visual.
20. **Renomear** — mostrar prévia do nome atual e do novo nome, com extensão preservada, prefixo+número e validação tudo-ou-nada.
21. **Remover** — aceitar token exato (`M09`) e endereço com valor variável (`S` remove `S2000`, `S1500`, etc.); mostrar prévia por programa.
22. **Linha de programa** — Explorer denso de **linha única** (DS): checkbox · nome mono · **chips logo após o nome** · modificado · tamanho · editar. **Sem caminho por linha** (pasta no topo). Contador de seleção **no cabeçalho** da tabela.
23. **Chips** — até 2 chips visíveis; a partir de 3, primeiro chip + contador/`+N`, expandindo inline; alerta âmbar nunca fica escondido.
24. **Verificação** — tela própria no menu, com ponte **Abrir no Verificador** herdando fila/programas marcados; se não houver fila, estado vazio com importar.

## Layout do painel (zonas)

```
┌──────┬──────────────────────────────────────────┐
│      │  EDITOR DE LOTE (topo · conteúdo central) │
│      │  [Substituir][Inserir][Renomear][Remover] │
│      │  campos da aba ativa…                      │
│ MENU │  ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄  │   ╔═══════════════╗
│ LAT. │  [+ Adicionar edição aos arquivos] ←esq.  │   ║ PAINEL DIREITO║
│ (DS) ├──────────────────────────────────────────┤   ║  ~½ da tela   ║
│      │  PROGRAMA E EDIÇÕES…        ☐ N selecion. │   ║  2 modos:     ║
│      │  ☐ O2500 [Substituir]          20/06 ✎    │   ║  · Editar code║
│      │  ☐ O2501 [Substituir][Renomear] 11:15 ✎   │   ║  · Importar   ║
│      │  ☐ O2502 [Inserir] ⚠            09:00 ✎   │   ║    pasta      ║
│      │  ☐ O2503 (sem edições)         16:45 ✎    │   ╚═══════════════╝
│      │                      ( ➕ Adicionar Progr.)│ ←FAB fixo (canto)
├──────┴──────────────────────────────────────────┤
│  RESUMO (rodapé):  N·N·N   [Verificador][Executar]│
└──────────────────────────────────────────────────┘
```

### Comportamentos por zona
- **Menu lateral** (esquerda): conforme design system; itens atuais + Verificação + futuras "em breve" desabilitadas; estado recolhido lembrado.
- **Editor de Lote** (topo, conteúdo central): segmented control de 4 abas; campos por aba — Substituir (de→para), Inserir (bloco + posição), Renomear (prévia prefixo+número; **tudo-ou-nada** na execução), Remover (token exato ou endereço com valor variável). Botão **"Adicionar edição aos arquivos"** em **linha própria à esquerda, sob os campos** (divisória pontilhada), desabilitado sem seleção, com dica dinâmica.
- **Área de Trabalho** (centro-inferior): fila importada com `O2500`, `O2501`, `O2502`, `O2503`; checkbox por linha + checkbox-mestre + **contador de seleção no cabeçalho**; **linha única densa** estilo Explorer (nome mono · **chips logo após o nome** · modificado · tamanho · editar), **sem caminho por linha**; chips clicáveis (gaveta de detalhe aninhada de→para + ✕); ícone âmbar em conflito; rola na vertical; **FAB "Adicionar Programas ao Editor"** fixo no canto inferior-direito.
- **Painel direito / Editar rápido** (~½ da tela): desliza ao clicar no lápis; G-code estado atual; busca de código; substituir ocorrência/item; ajuste manual; **Salvar grava imediatamente**; Fechar volta sem perder contexto. Mesmo painel atende ao **modo Importar** (programas da pasta lembrada).
- **Barra de resumo** (rodapé): contagens coerentes com a simulação visível; Executar → confirmação → gravação → relatório; ação de ponte **Abrir no Verificador** quando fizer sentido.

## Critérios do mockup final

- Criar o arquivo final em `mockups/FlowNC_painel_final_aprovado.html`.
- Usar tema claro como padrão.
- Usar somente tokens/componentes do `docs/_canonico/design-system.html`.
- Demonstrar todos os estados obrigatórios listados nas decisões.
- Não usar mockup anterior como base.
- Manter este documento e `docs/_canonico/PAINEL-LOTE-WSD-v2.md` espelhados após qualquer ajuste.

## Próximos passos
1. `/opsx:propose` usando este documento como entrada (proposal + design + tasks).
2. Construir `mockups/FlowNC_painel_final_aprovado.html` seguindo o design system (azul=marca / laranja `#E85D04`=ação; IBM Plex Sans + Mono embutidas).
3. **Gate MOCKUP PRIMEIRO**: revisão visual do Mestre, zona por zona, antes de portar ao app (`flownc/`).

*FlowNC · Documento do mockup derivado do WSD v2.0 · 24/06/2026 (refino visual: contraste/zonas, conteúdo centralizado, indicadores após o nome, gaveta redesenhada, FAB, painel ½ tela, lista densa)*
