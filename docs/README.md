# Documentação do FlowNC — índice

Mapa de navegação. **A fonte da verdade é `docs/_canonico/02-CONTEXTO-FLOWNC.md`** — leia-o primeiro. O contrato visual é o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.

> Organização por **ciclo de vida**: contratos canônicos (não mudam sem autorização do Mestre) ficam separados dos documentos vivos (mudam na rotina). Não há cópias duplicadas — cada documento existe num único lugar.

## `docs/_canonico/` — contratos (só mudam com autorização do Mestre)
Numerados por importância (`00`=índice, `01`=contrato visual…):
- **`01-PAINEL-CONTRATO-VISUAL.html`** ★ — **contrato visual do painel** (mockup refinado aprovado 24/06/2026, fonte única de layout/comportamento; onde algo divergir, o mockup vence). **É também a UI real executável**: o app carrega este HTML via QWebEngine (ver `07`); corrigir a interface = editar este arquivo.
- **`02-CONTEXTO-FLOWNC.md`** ★ — fonte de verdade única (produto, problema, experiência, estado).
- `03-DESIGN-SYSTEM.html` — **fonte dos tokens/componentes** (o HTML é a verdade, alinhado ao mockup) · `04-DESIGN-SYSTEM.md` (referência escrita) · `05-MAPA-ELEMENTOS.md` (mapa derivado).
- `06-PRD.md` · `08-DECISOES.md` — especificação e decisões travadas.
- `07-ARQUITETURA.md` — estrutura técnica (pastas, módulos, stack) + **contrato da ponte UI↔Python** + contrato de domínio CNC.
- `09-GUIA-INTERACOES.md` — guia de interações.
- `10-RESPONSIVIDADE.md` — dimensionamento e breakpoints (alinhado ao mockup).

## Vivos (mudam na rotina, sem autorização)
- `docs/operacional/HISTORICO-VERSOES.md` — changelog/versionamento do contexto.
- `docs/operacional/PROTOCOLO-*.md` — protocolos de sessão (abrir só quando o gatilho do CLAUDE.md pedir): TESTES · LIMPEZA · REVISAO-DE-PLANO · MELHORIAS (diagnóstico→implementação→verificação) · REVISAO-VISUAL (pós-implementação) · BUILD-EXE.
- `docs/PLANEJAMENTO/` — planos pendentes de execução (ex.: `PLANO-VERIFICACAO-REFATORACAO.md`). Planos concluídos vão para `_arquivo/AAAA-MM-DD/`.
- `PLAN.md` (raiz) — plano de execução vivo. *(Fica na raiz: exigência das skills `plan-*`.)*
- `HANDOFF.md` (raiz) — estado entre sessões. *(Fica na raiz: lido pelos gatilhos de sessão.)*
- `CONTRIBUTING.md` (raiz) — como rodar e testar.

## Apoio / referência
- Detalhe de telas/fluxos: `docs/_canonico/09-GUIA-INTERACOES.md` (subordinado ao mockup `01-PAINEL-CONTRATO-VISUAL.html`). Material visual/textual antigo vive em `_descarte/` e **não é contrato**.

## Como rodar
Ver `CONTRIBUTING.md` (raiz).
