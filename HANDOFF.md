# Handoff — FlowNC — 2026-08-04

Status: revisão documental completa após descoberta que derrubou premissas centrais dos canônicos. Plano de desempenho "pasta grande" segue pausado (etapas 1.1–5/13; FILA item 4).

Feito nesta sessão:
- **Sessão de descoberta com o Mestre** (operador CNC em atividade) derrubou 8 premissas do material canônico. Relato consolidado em `C:\Users\USUARIO\Desktop\Refatoração_flowNC\RESPOSTA-02-PASSO-A-PASSO.md`.
- **`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` criado** — canônico do **processo** ("o que acontece"). O `13` fica com a **dor** ("onde dói"). Divergência entre os dois → **o `14` vence**.
- **`13-PANORAMA-DA-DOR.md` refundado** — agora **5 dores**: 1 Fila magazinada · 2 Assimetria · 3 **Sequência digitada no painel (nova)** · 4 **Conferência dirigida** (substitui "Lista cega", que foi negada pelo operador) · 5 Edição pontual (rebaixada — é rara).
- **Achados que passam a ser lei:** trabalho **não é linear** (6 caminhos por evento, A–F); workflow padrão **não usa magazine**; editor útil em **30–40% do tempo**; lote real **6–10 programas, dobrando para 12–20** com `G54`+`G55`; **substituir código** é a ação central e **irrevogável sem rastro**; **Bloco de Notas não é vilão** (é costume); gestão quer **máquina não parada em qualquer horário**, não produção noturna; ferramenta precisa ser **agnóstica de fabricante** (saída editável).
- **Etapa nunca documentada:** após editar e conferir, o operador **digita à mão no painel da máquina** o programa de chamada (`M198 P2001;`…), linha por linha, e confere rodando em vazio. Virou a função **#12 Montagem de sequência** (`12-FUNCOES-DO-SISTEMA.md`).
- **Corrigidos:** `02` (§6.2 reescrita: 7 passos lineares → 6 caminhos), `12` (substituir subiu a #1; coluna "Caminhos"; função #12), `06-PRD` (M-01 80%→50%, M-02 reformulada, 2 riscos → 🔴), `07` (escopo da máquina de estado; contrato de agnosticismo), `08` (**decisões `#18`–`#22`**), `09` (vocabulário; ambiguidade de "fila"), `05` (2 lacunas de componente), `00-LEIA-ME`, `docs/agente-treinamento/01-FLOWNC-ESSENCIAL.md`, `docs/operacional/CAPACIDADES-PARA-DESCOBERTA-ISOLADA.md`.

Onde parou: etapas 1–6 do plano concluídas. Plano em `C:\Users\USUARIO\.claude\plans\de-acordo-com-o-curried-gosling.md`.

Próximo passo:
1. Etapa 7 — `docs/PLANEJAMENTO/IDEIA-SEQUENCIADOR-DE-PRODUCAO.md` deixa de ser esboço; corrigir premissa errada (o operador **digita no painel**, não transfere arquivo).
2. Etapa 8 — specs OpenSpec (`tela-verificacao` sem Purpose; `compositor-v4-abas`).
3. Etapa 9 — item 4.1 na `docs/planos/FILA.md`; `LESSONS.md` L604 ("3 cenários verdadeiros" → 6 caminhos).
4. Depois: copy/marketing será **refeita** a partir desta atualização (fora do escopo desta rodada, por ordem do Mestre). Contrato visual `01-*.html` não tocado — lacunas de UI viram plano separado.

Blockers: nenhum.
Arquivos tocados: `docs/_canonico/` (14 novo; 13, 02, 12, 06, 07, 08, 09, 05, 00 corrigidos), `docs/agente-treinamento/01-*`, `docs/operacional/CAPACIDADES-*`, `HANDOFF.md`.
Retomar com: "continuar"
