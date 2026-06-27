# Handoff

etapa_concluida: editor-2d-espec-design
proximo_comando: gerar mockup navegável do Editor 2D
status: pronto

## Resumo da sessão (27/06/2026)
Nova tela: **Editor de Código CNC (Editor 2D)**. Validei a pesquisa `~/Downloads/FlowNC_Editor_CNC_Planejamento_v1.md`, fiz entrevista de refino (8 decisões via AskUserQuestion) e entreguei o descritivo técnico **só de design/interação** em `docs/EDITOR-2D-ESPEC-DESIGN.md`.

## Decisões travadas (no doc, §2)
- Paleta de snippets = painel FIXO ao lado (não flyout) + busca global no topo.
- Inserir: clique insere + botão "substituir seleção" (base) + **cursor inteligente** (substituir↔inserir ponto-a-ponto na linha, Enter aplica).
- Painel direito = **lista de programas compartilhada com o Lote** (mesma área de trabalho); status 3-estados `◌ aberto / ● editado / ✓ salvo`.
- Sync Lote↔Editor em tempo real; gravação no disco **explícita** (salvar), com desfazer.
- Editor simples do Lote MANTÉM (verificação rápida); Editor 2D = edição robusta/criar do zero.
- Barra-guia fixa no rodapé narrando cada passo (histórico ~3 linhas).
- Dialeto: Fanuc foco; demais "em breve". Snippets com CRUD ("Meus snippets").
- Escopo do mockup: visão completa (9 estados listados no §8).

## Onde parou
Documento criado e aprovado verbalmente; aguardando seguir.

## Próximo passo
Gerar o mockup navegável do Editor 2D a partir do §8, fiel ao contrato visual `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` + Design System.

Retomar com: "continuar"
