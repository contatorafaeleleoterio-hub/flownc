# Handoff — FlowNC — 2026-08-04

Status: revisão documental completa + exe 4.0.7-beta publicado + limpeza de docs inativos. Plano de desempenho "pasta grande" segue pausado (etapas 1.1–5/13; FILA item 4).

⚠ **Pendência única:** renomear a pasta da descoberta de `Desktop\Refatoração_flowNC` para `Desktop\Painel_CNC_Descoberta` — travou porque a sessão do outro agente estava com a pasta aberta. Fechar aquela sessão e o Explorer, renomear, e religar as referências no `BRIEFING-DESCOBERTA-ISOLADA.md` §1/§4 e na memória.

**Build e publicação (resolvido nesta sessão):** a release no ar era a `v4.0.1-beta` de 03/07 — 6 versões atrás — e **fechava o app** ao expirar o beta em 01/09. A correção existia desde 26/07 e nunca subira. Buildado e publicado o **4.0.7-beta** (tag e nome do zip mantidos; nenhuma URL do site mudou, sem redeploy). Porteiro zerado.

**Limpeza (resolvido nesta sessão):** 37 arquivos para `docs/_arquivo/2026-08-04-sem-previsao/` com MANIFESTO — monetização inteira (frente ⛔ off, debate PDAA encerrado na fase 3b) e 6 planos parados sem citação em guia vivo. `MEMORY.md` 118 → 70 linhas (cabeçalho e índice antigos colados acima do arquivo real; conferido com `comm`, zero perdido).

**Descoberta do painel (em andamento):** perguntas 1 a 4 respondidas na pasta isolada. Gatilho novo `descoberta` → `docs/operacional/BRIEFING-DESCOBERTA-ISOLADA.md` carrega o estado inteiro. Regras da entrevista viraram `00-COMO-TRABALHAR.md` na pasta isolada (o chat evapora; arquivo persiste). Vestígios do nome do produto removidos de lá — arquivos, conteúdo e histórico do git.

Feito na primeira parte da sessão:
- **Sessão de descoberta com o Mestre** (operador CNC em atividade) derrubou 8 premissas do material canônico. Relato consolidado em `C:\Users\USUARIO\Desktop\Refatoração_flowNC\RESPOSTA-02-PASSO-A-PASSO.md`.
- **`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` criado** — canônico do **processo** ("o que acontece"). O `13` fica com a **dor** ("onde dói"). Divergência entre os dois → **o `14` vence**.
- **`13-PANORAMA-DA-DOR.md` refundado** — agora **5 dores**: 1 Fila magazinada · 2 Assimetria · 3 **Sequência digitada no painel (nova)** · 4 **Conferência dirigida** (substitui "Lista cega", que foi negada pelo operador) · 5 Edição pontual (rebaixada — é rara).
- **Achados que passam a ser lei:** trabalho **não é linear** (6 caminhos por evento, A–F); workflow padrão **não usa magazine**; editor útil em **30–40% do tempo**; lote real **6–10 programas, dobrando para 12–20** com `G54`+`G55`; **substituir código** é a ação central e **irrevogável sem rastro**; **Bloco de Notas não é vilão** (é costume); gestão quer **máquina não parada em qualquer horário**, não produção noturna; ferramenta precisa ser **agnóstica de fabricante** (saída editável).
- **Etapa nunca documentada:** após editar e conferir, o operador **digita à mão no painel da máquina** o programa de chamada (`M198 P2001;`…), linha por linha, e confere rodando em vazio. Virou a função **#12 Montagem de sequência** (`12-FUNCOES-DO-SISTEMA.md`).
- **Corrigidos:** `02` (§6.2 reescrita: 7 passos lineares → 6 caminhos), `12` (substituir subiu a #1; coluna "Caminhos"; função #12), `06-PRD` (M-01 80%→50%, M-02 reformulada, 2 riscos → 🔴), `07` (escopo da máquina de estado; contrato de agnosticismo), `08` (**decisões `#18`–`#22`**), `09` (vocabulário; ambiguidade de "fila"), `05` (2 lacunas de componente), `00-LEIA-ME`, `docs/agente-treinamento/01-FLOWNC-ESSENCIAL.md`, `docs/operacional/CAPACIDADES-PARA-DESCOBERTA-ISOLADA.md`.

Onde parou: etapas 1–6 do plano concluídas. Plano em `C:\Users\USUARIO\.claude\plans\de-acordo-com-o-curried-gosling.md`.

Próximo passo:
1. **Renomear a pasta da descoberta** (ver pendência no topo) — 2 minutos, destrava o resto.
2. **Continuar a descoberta:** gatilho `descoberta`, depois `responder` para redigir a próxima resposta. A pergunta 4 já foi respondida; falta gravar o corte da resposta 2 (só os 3 fatos de comportamento — ver `DESCOBERTA-RESPOSTAS.md`).
3. **FILA 4.2** — copy e marketing **refeitos** a partir dos canônicos novos. Tudo no ar deriva de premissas derrubadas. Ordem do Mestre: refazer, não remendar.
4. **FILA 4.3** — lacunas de UI no contrato visual (`M198` ausente na biblioteca; dialetos "1 ativo + 3 em breve"; Verificador "Em breve" contradizendo 2 docs).
5. **FILA 4** — retomar o desempenho de pasta grande, etapa 6 de 13 (lista virtualizada).

Sugestão registrada em `LESSONS.md`: acrescentar ao `verificar_projeto.py` um check de **release publicada × versão local** — hoje ele só compara exe local × código local, e foi por isso que a v4.0.1 ficou um mês no ar com o fechamento automático.

Blockers: nenhum.
Arquivos tocados: `docs/_canonico/` (14 novo; 13, 02, 12, 06, 07, 08, 09, 05, 00 corrigidos), `docs/agente-treinamento/01-*`, `docs/operacional/CAPACIDADES-*`, `HANDOFF.md`.
Retomar com: "continuar"
