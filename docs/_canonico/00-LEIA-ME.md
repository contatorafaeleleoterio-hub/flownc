# `_canonico/` — documentos canônicos (PROTEGIDOS)
> **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/03-DESIGN-SYSTEM.html`, alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par. Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.

Esta pasta contém os **contratos** do FlowNC: a fonte de verdade do produto, da arquitetura, do design e do negócio. Os arquivos são **numerados por importância** (`00`=índice, `01`=contrato visual, e assim por diante).

**Regra:** os arquivos aqui **não podem ser alterados sem autorização explícita do Mestre.** Qualquer mudança nestes documentos precisa de aprovação antes de ser feita.

> **★ REGRA DE FIDELIDADE VISUAL (inegociável — qualquer nova implementação):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato `01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `03-DESIGN-SYSTEM.html`/`04`**. **Proibido "port aproximado":** divergência de layout, espaçamento, cor, tipografia, componente, estado ou comportamento é **defeito a corrigir contra o contrato/DS**, não variação aceitável. Conferir **item a item** antes de fechar qualquer tarefa visual.

- `00-LEIA-ME.md` — este índice.
- **`01-PAINEL-CONTRATO-VISUAL.html`** — **contrato visual do painel** (mockup refinado aprovado 24/06/2026); fonte única de layout/comportamento. Onde algo divergir, **o mockup vence**. **É também a UI real executável** — o app carrega este HTML via QWebEngine (ver `07-ARQUITETURA.md`); corrigir a interface = editar este arquivo.
- **`02-CONTEXTO-FLOWNC.md`** — fonte de verdade central (produto, problema, experiência, estado).
- **`03-DESIGN-SYSTEM.html`** — tokens/componentes (o HTML é a verdade, alinhado ao mockup) · `04-DESIGN-SYSTEM.md` (referência escrita) · `05-MAPA-ELEMENTOS.md` (mapa derivado).
- `06-PRD.md` · `08-DECISOES.md` — especificação e decisões travadas.
- `07-ARQUITETURA.md` — estrutura técnica + **contrato da ponte UI↔Python** + contrato de domínio CNC.
- `09-GUIA-INTERACOES.md` — guia de interações.
- `10-RESPONSIVIDADE.md` — dimensionamento/breakpoints (alinhado ao mockup).
- **`13-PANORAMA-DA-DOR.md`** — **mapa canônico da dor** (relato primário do Mestre, 03–04/08/2026): hierarquia das **5 dores**, função principal do painel (fila magazinada), tempos oficiais de edição (5–10+ min manual → 2–4 min FlowNC) e os 3 indivíduos-alvo (operador · programador CAM · gestão); base de todo posicionamento/copy. Responde **"onde dói"**.
- **`14-ROTINA-REAL-DO-OPERADOR.md`** — **mapa canônico do processo** (mesma fonte, 04/08/2026): os **seis caminhos** disparados por evento, as ações de edição, o tamanho real do lote (**6–10 programas, dobrando para 12–20** com duas peças `G54`+`G55`), a **montagem de sequência digitada no painel da máquina**, o mapa de erros e as três camadas de reversibilidade. Responde **"o que acontece"**. **Divergência entre o `13` e o `14` → o `14` vence.** Ler o §2 antes de especificar qualquer função ou tela.
- Versionamento/changelog destes contratos: `../operacional/HISTORICO-VERSOES.md`.

Documentos **vivos** (que mudam na rotina) ficam fora daqui: `../operacional/` e a raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`). Testes práticos/QA: `../operacional/PROTOCOLO-DE-TESTES.md` (abrir só quando o Mestre pedir testes). Limpeza/arquivamento: `../operacional/PROTOCOLO-DE-LIMPEZA.md` (abrir só quando o Mestre pedir limpeza). Índice geral: `../README.md`.
