# Painel de Edições em Lote — WSD v2.0 — Documento do Mockup (operacional)

> **Documento DERIVADO.** A fonte canônica descritiva (espelho do mockup, com a lógica e a manutenção) é **`docs/_canonico/PAINEL-LOTE-WSD-v2.md`** — leia-o primeiro. Este aqui é o resumo operacional para construir o mockup. Se houver divergência, o canônico prevalece; ao alterar o mockup, atualize **os dois**.
> Contrato visual: `docs/_canonico/design-system.html`. Não há painel anterior a herdar — desenho do zero.

## Princípio central

O foco é **o programa, não a alteração**. As edições não vivem em lista separada — são **anexadas a cada programa** e exibidas como chips na própria linha. Modelo mental: *"vejo o programa e tudo o que vai acontecer com ele."*

## Decisões fechadas

1. **Chips de edição** (antes "badges" S/I/R/X) — chips com **ícone + palavra da ação**, coloridos e consistentes: *Substituir · Inserir · Renomear · Remover*. Linha com muitas edições **colapsa para ícone + contador** (ex: `⚙ 3`) que expande ao clicar. Texto > letra críptica (público não-técnico).
2. **Interação do chip** — clicável, **revelação progressiva**: expande detalhe inline na própria linha (de→para + ✕ para desfazer aquela edição), sem sair da área de trabalho.
3. **Alvo da edição** — só nos programas **marcados via checkbox**. Botão "Adicionar edição aos arquivos" **desabilitado** (com dica) quando nada marcado.
4. **Origem dos programas** — **fila importada manual** (estática) via seletor nativo do Windows. Sem espelho ao vivo da pasta.
5. **Edições são planejadas (pending)** — só se materializam ao clicar **"Executar"**. Os chips são o *plano*; o de→para no detalhe inline é a conferência.
6. **Painel direito** — ícone **lápis "Editar"** na linha abre painel que desliza da direita mostrando o **G-code no estado atual real** (antes = original; depois de executar = atualizado). Ajuste pontual manual. Fecha sem perder contexto. Overlay com leve escurecimento do fundo.
7. **Abas do Editor de Lote** — **abas fixas (segmented control)**, campos trocam abaixo. Padrão **Substituir**. Botão "Adicionar edição aos arquivos" fixo.
8. **Executar** — **Confirma → grava → relatório**: diálogo (X programas · Y alterações · Z avisos), grava ao confirmar (sobrescreve o original, como hoje), relatório final por programa; chips viram "aplicado".
9. **Verificação** — **tela/aba própria** no menu (relatório código × programa antes de publicar), não embutida no Executar.
10. **Menu lateral** — comportamento **já definido no design system canônico** (itens + recolhimento). Funções futuras **desabilitadas / "em breve"**. (Desconsiderar "círculo preto".)
11. **Animações** — **sutis e rápidas** (~150-200ms, ease-out, industrial): painel desliza suave, chips com leve fade, abas trocam sem salto.
12. **Conflito/pendência** — **ícone de alerta âmbar + detalhe ao clicar** no chip conflitante; linha permanece calma (destaque forte só para erro bloqueante). Contador de avisos soma na barra de resumo.

## Layout do painel (zonas)

```
┌──────┬──────────────────────────────────────────┐
│      │  EDITOR DE LOTE (topo central)           │
│      │  [Substituir][Inserir][Renomear][Remover]│
│ MENU │  campos da aba ativa ………………… [+ Adicionar│      ┌─────────┐
│ LAT. │                       edição aos arquivos]│      │ EDITOR  │
│ (DS) ├──────────────────────────────────────────┤      │ DIREITO │
│      │  ÁREA DE TRABALHO (centro-inferior)      │      │ desliza │
│      │  [+ Importar]            ☑ selecionar tudo│      │ G-code  │
│      │  ☐ Programa A  [Substituir]        ✎      │      │ estado  │
│      │  ☐ Programa B  [Substituir][Renomear] ✎   │      │ atual   │
│      │  ☐ Programa C  [Inserir] ⚠            ✎   │      └─────────┘
│      │  ☐ Programa D  (sem edições)        ✎     │
├──────┴──────────────────────────────────────────┤
│  BARRA DE RESUMO (rodapé fixo)                   │
│  N programas · N alterações · N avisos [Executar]│
└──────────────────────────────────────────────────┘
```

### Comportamentos por zona
- **Menu lateral** (esquerda): conforme design system; itens atuais + Verificação + futuras "em breve" desabilitadas; estado recolhido lembrado.
- **Editor de Lote** (topo central): segmented control de 4 abas; campos por aba — Substituir (de→para), Inserir (bloco + posição), Renomear (padrão; **tudo-ou-nada** na execução), Remover (código-alvo = troca-por-vazio mantendo a linha). Botão desabilitado sem seleção.
- **Área de Trabalho** (centro-inferior): fila importada; checkbox por linha + checkbox-mestre "selecionar tudo"; chips clicáveis (expandem inline de→para + ✕); ícone lápis "Editar"; ícone âmbar em conflito; rola na vertical.
- **Painel direito**: desliza ao clicar no lápis; G-code estado atual; ajuste manual; Salvar/Fechar volta sem perder contexto.
- **Barra de resumo** (rodapé): contagens reais (não estimadas); Executar → confirmação → gravação → relatório.

## Próximos passos
1. `/opsx:propose` usando este documento como entrada (proposal + design + tasks).
2. Construir o mockup HTML seguindo o design system (azul=marca / laranja `#E85D04`=ação; IBM Plex Sans + Mono embutidas).
3. **Gate MOCKUP PRIMEIRO**: revisão visual do Mestre, zona por zona, antes de portar ao app (`flownc/`).

*FlowNC · Documento do mockup derivado do WSD v2.0 · 23/06/2026*
