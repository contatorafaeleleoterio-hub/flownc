# Proposta de Redesign — Tela de Lote (FlowNC) — Resumo executivo

> Documento completo e canônico (análise, decisões, porquês, melhorias, riscos, checklist de
> fidelidade e plano do painel) está no projeto:
> `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\PROPOSTA-REDESIGN-LOTE.md`

## Problema
Operadores se perdem: a tela não comunica o que fazer nem em que ordem.

## As 5 decisões (perguntas abertas resolvidas)
- **Q1 — Menu recolhível: PUSH**, nunca overlay; o menu nunca some, só encolhe.
- **Q2 — Stepper dentro da tela Lote** (cinza, nunca laranja), não no cabeçalho global.
- **Q3 — Rail 84px com rótulo de texto**; 56px só-ícone só como modo opcional.
- **Q4 — Lista de arquivos visível desde o início**, sem mostrar "quantos serão afetados" (número real só no Conferir).
- **Q5 — Mockup das 5 telas** (Lote, Editor, Códigos, Histórico, Verificar), não só do Lote — "4 views" estava desatualizado.

## 3 conflitos a corrigir antes de desenhar
1. O app/mockup ainda diz "4 telas" — tem que virar **5** (com a tela Verificar).
2. **Modelo de seleção:** marcar com caixinha (recomendado) × carrinho — decisão do Mestre, vendo visualmente.
3. A tela **Verificar** ainda não existe em nenhum mockup — nasce nesta fase.

## Próximo passo
Aprovar o painel **parte por parte** (de cima para baixo). Com tudo aprovado, criar o mockup como
painel real do sistema (sem textos/numéricos explicativos), dentro do shell do `painel_final_aprovado.html`.
