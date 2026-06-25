# PLAN — FlowNC (PLANO ÚNICO E CANÔNICO)

status: concluído · última revisão: 2026-06-25 (Fase 3 executada e aprovada) · **Fase 3 concluída 2026-06-25**: validação final de testes pytest (204 verdes), ruff check, mypy estrito e sincronização da documentação realizadas. **Plano 100% concluído.**

> Atualização 2026-06-23: a change `nova-proposta-painel` fechou a fase de descoberta (blueprint aprovado). A direção WSD v2.0 foi validada zona a zona com o Mestre em 23/06/2026 — wireframes (GATE 1) ✅ aprovados. Change OpenSpec `mockup-painel-wsd-v2` criada e validada (`openspec validate --strict` ✓, 4/4 artefatos).
>
> ⚠ **SUPERADO (2026-06-24):** a frase original "aguarda `/opsx:apply` para construir o mockup" **não vale mais** — o mockup **já foi construído e refinado/aprovado** (24/06/2026). **Não construir nem reconstruir o mockup.** A fonte única é `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (ver a definição de contrato logo abaixo e a Nota de validação no início da Parte C).

> **ESTE É O ÚNICO PLANO.** Substitui e unifica o laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` (que fica só como laudo técnico detalhado por item) e qualquer versão anterior deste `PLAN.md`. Para executar, siga **somente este arquivo**.
>
> Contexto completo: `docs/_canonico/02-CONTEXTO-FLOWNC.md` (fonte de verdade textual). **Contrato visual — fonte ÚNICA da verdade do desenho: o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`**, na versão **refinada e aprovada pelo Mestre em 24/06/2026**. Onde qualquer documento divergir do mockup, **o mockup vence**. Estado entre sessões: `HANDOFF.md`.

## Regra de ouro (inegociável)
Nenhuma UI nasce no app sem estar **antes no mockup aprovado** (derivado da nova proposta de painel). Divergência mockup↔app = dívida a quitar. Verificação sempre no venv `flownc/.venv` (PySide6 6.11.1): `pytest` + `mypy` + `ruff` verdes, zero regressões.

**★ Fidelidade visual (inegociável — qualquer nova implementação):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `03`/`04`**. **Proibido "port aproximado":** divergência de layout, espaçamento, cor, tipografia, componente, estado ou comportamento é **defeito a corrigir contra o contrato/DS**, não variação aceitável. Conferir **item a item** antes de fechar; ao refinar o contrato, re-sincronizar o app na mesma leva. (Ver decisão `#15` em `08-DECISOES.md`.)

## Glossário (termos recorrentes — para qualquer agente externo entender sem abrir outros docs)
- **WSD v2.0** — nome da direção/versão aprovada do painel de Edições em Lote (é um rótulo da versão, não uma sigla a ser expandida aqui). Suas especificações de fluxo e comportamento estão em `docs/_canonico/09-GUIA-INTERACOES.md`.
- **mockup-contrato** — `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`: o protótipo HTML/CSS **refinado e aprovado (24/06/2026)**; é o contrato visual e comportamental do painel e a **fonte única da verdade do desenho**. Qualquer divergência (app, DS ou outro doc) é dívida a quitar contra ele. Material de painéis anteriores fica em `_descarte/` e não deve ser consultado.
- **DS** — `docs/_canonico/03-DESIGN-SYSTEM.html`: a fonte dos **tokens** visuais (cores, tipografia, componentes, estados). O DS é mantido **alinhado ao mockup-contrato**; em conflito de token, vale o valor que está no mockup refinado e o DS é corrigido para refleti-lo.
- **segmented control** — grupo de abas em botões lado a lado (aqui: Substituir · Inserir · Renomear · Remover); trocar de aba muda só os campos abaixo, sem alterar a altura da seção.
- **chip** — etiqueta da edição anexada **na linha do programa** (cor por operação); clicável, abre o detalhe inline (`.exprow-expand`).
- **edição órfã** — grupo de uma edição que ficou **sem nenhum programa** (ex.: removeu o último); o cartão fica âmbar e bloqueia o CTA até ser resolvido.
- **borda de palavra CNC** — regra do `matcher` que casa o código exato **sem** casar dentro de outro (encontra `M09`, mas não dentro de `M091`).
- **relatório código × programa** — tabela que cruza cada código procurado com cada programa marcado, indicando presente / ausente / quantidade.
- **swap** — tipo "troca de código" na configuração salva (`config_store`), distinto de "inserir bloco" e "renomear".
- **casca / casca interativa** — protótipo navegável em HTML/CSS (estrutura e interações, sem lógica de produção).
- **GATE (🚦)** — parada obrigatória de aprovação; não avançar enquanto o critério não for satisfeito.
- **`[CRÍTICO]`** — passo que não pode ser pulado nem feito "às cegas".

## Parte A — Histórico concluído (não reabrir)
- **Fase 0 — Continuidade** ✅ — plano + `CONTEXTO-FLOWNC.md` + protocolos de sessão.
- **Fase 1 — Renomear programa** ✅ (2026-06-15) — change `renomear-programa-lote` **arquivada** (core `rename_file.py`, 3ª aba, conferência/publicação em 2 fases).
- **Fase 2 — Padronizar cartões e ações** ✅ (2026-06-15) — change `padronizar-cartoes-e-acoes` **arquivada** (botão de ação único Editar/Duplicar/Excluir; cartões read-only; lista estilo Explorer).
- **Fase 3 — Logo e identidade** ✅ (2026-06-15) — change `sincronizar-logo-identidade` **arquivada** (símbolo do rail alinhado à marca; logo no topo/rail/janela).
- **Fase 4 — Descoberta e Proposição** ✅ (2026-06-23) — Wireframes conceituais e 24 decisões de layout aprovadas zona a zona pelo Mestre (GATE 1 ✅).
- **Fase 5 — Mockup de Alta Fidelidade** ✅ (2026-06-24) — Casca interativa em HTML/CSS criada em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e aprovada pelo Mestre (GATE 2 ✅). Change `mockup-painel-wsd-v2` arquivada.

---

## Parte C — Fluxo de execução (passos atômicos)

> **Como ler esta parte (passos por change C1–C8 e G.2b quebrados em sub-passos de um verbo em 2026-06-24 etapa 3/5; resiliência de FASE 2+ adicionada em 2026-06-17 etapa 4/5; resiliência de FASE 1.5 + GATE 2 + P2.0 adicionada em 2026-06-23 etapa 4/5; resiliência dos sub-passos atomizados revisada e sub-passos de maior risco C3.2/C7.1 marcados `[CRÍTICO]` em 2026-06-24 etapa 4/5):** cada passo tem **um verbo de ação** e **um critério de conclusão mensurável** (entre `→` no fim). Cada passo traz também **✔ Verificar** (como confirmar o sucesso antes de avançar) e **✖ Se falhar** (fallback ou parada segura). Passos marcados **`[CRÍTICO]`** não podem ser pulados nem feitos "às cegas": se falharem, **parar e reportar ao Mestre**, nunca improvisar. A ordem é de cima para baixo. As listas C.1 (conteúdo do mockup) e C.2 (escopo de cada change) são **referência de conteúdo**, não passos.
>
> **Regra de segurança transversal:** antes de qualquer passo que altere arquivos (`apply`, edição de código, migração de config, persistência), o repositório deve estar **limpo** (`git status` sem mudanças pendentes não commitadas) — assim qualquer falha se desfaz com `git restore`/`git checkout`. Se o passo falhar e deixar o working tree sujo, o fallback padrão é **reverter (`git restore .`) e reportar**, em vez de seguir por cima de um estado quebrado.
>
> **⚠ Nota de validação (2026-06-25):** O mockup-contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` já está construído, refinado e aprovado. A change de FASE 2 `portar-painel-refinado-app` já foi criada. A estrutura de fases, critérios e a barreira **P2.0** abaixo guiam a execução; siga o estado das changes a partir do ponteiro atual em `HANDOFF.md`.

### FASE 2 — Execução por change OpenSpec (uma por vez, ordem C1→C8)
> **Estado (2026-06-25):** change `portar-painel-refinado-app` (porta o painel refinado ao app `flownc/`) implementada **39/41** — Seção 9 fechada: `pytest` **197 passed** (zero regressão) + smoke das 4 telas OK. Falta só `/opsx:archive` (aguarda aprovação do Mestre). Dívida de sincronia restante: saneamento de doc/Design System.
>
> Padrão de cada change Cn (4 passos atômicos): **propose → apply → verificar → archive**. Itens e escopo de cada uma estão na tabela C.2. C6 não tem mockup e não depende do mockup aprovado — pode ser executada em qualquer ordem após **P2.0** (único item sem mockup; sua execução não depende da posição de outras changes).
>
> **Contexto:** as changes C1–C8 e os itens I1–I13/P1–P5 foram escritos contra o app ATUAL. O mockup aprovado (GATE 2) pode ter mudado zonas, removido ou fundido elementos. O passo P2.0 abaixo é a barreira obrigatória antes de executar qualquer change.

- **P2.0 `[CRÍTICO]`** Revisar o escopo de cada change C1–C8 da tabela C.2 contra `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` aprovado e anotar o que mudou, sumiu ou se fundiu → tabela C.2 updated com escopo pós-mockup; nenhuma change marcada para execução sem ter passado por esta revisão.
  - ✔ Verificar: cada linha da tabela C.2 foi confrontada com o mockup aprovado; linhas obsoletas marcadas com ~~riscado~~ e motivo; linhas com escopo alterado atualizadas. **Confirmar antes de começar que a referência usada é o mockup-contrato refinado/aprovado (fonte única — ver topo do PLAN), NÃO o material antigo em `_descarte/`.**
  - ✖ Se houver QUALQUER dúvida sobre qual arquivo é o contrato: **parar e confirmar com o Mestre antes de calibrar** — calibrar contra material errado contamina toda a FASE 2.
  - ✖ Se uma change inteira se tornar irrelevante (ex.: elemento não existe no mockup novo): marcar como obsoleta, anotar o motivo na tabela e **reportar ao Mestre** antes de eliminar — pode haver implicação de escopo que precisa de decisão. ✖ Se o escopo tiver crescido além do que a tabela C.2 original previa: criar nova proposta OpenSpec antes de iniciar o `apply`. **Não pular P2.0 com "vai dar certo" — a FASE 2 depende desta calibração.**

Para **cada** change `Cn` na ordem C1 → C2 → C3 → C4 → C5 → C6 → C7 → C8 (confirmar **repo limpo** antes de iniciar cada change):
- **Cn.a** Rodar `/opsx:propose` descrevendo o escopo da linha Cn em C.2 → pasta `openspec/changes/<nome-da-change>/` criada com `proposal.md` + `tasks.md`.
  - ✔ Verificar: pasta criada com os dois arquivos; `tasks.md` cobre o escopo da linha Cn em C.2.
  - ✖ Se falhar: refinar a descrição e rodar `/opsx:propose` de novo; não seguir para o `apply` sem proposta válida.
- **Cn.b** Rodar `/opsx:apply` na change → todas as tasks de `tasks.md` marcadas `[x]`.
  - ✔ Verificar: nenhuma task `[ ]` restante.
  - ✖ Se falhar: se uma task quebrar o código, **parar nessa task**, reverter o que ela tocou (`git restore`) e reportar — não pular para a próxima task nem "improvisar" a implementação.
- **Cn.c `[CRÍTICO]`** Rodar `pytest` + `ruff` + `mypy` no venv `flownc/.venv` → 3 comandos terminam com código 0, zero regressões.
  - ✔ Verificar: os 3 comandos saem com código 0; nº de testes ≥ ao da change anterior (sem testes sumindo).
  - ✖ Se falhar: **não arquivar a change**. Corrigir até verde; se a regressão não for trivial, reverter a change inteira (`git restore .`) e reabrir o `apply`. Esta é a barreira de qualidade — nunca avançar para `Cn.d` com vermelho.
- **Cn.d** Rodar `/opsx:archive` na change → pasta movida para `openspec/changes/archive/`.
  - ✔ Verificar: pasta em `openspec/changes/archive/`; specs vivas afetadas atualizadas (D.2).
  - ✖ Se falhar: se o archive reclamar de specs desatualizadas, atualizar a spec citada e rearquivar; só então sincronizar docs (D.3).

Passos específicos a executar **dentro** do `apply` de cada change (cada sub-passo = **um verbo + um critério mensurável**; a resiliência ✔/✖ vale para a change inteira):

- **C1 (`limpeza-rodape-lote`)** — I6 + I10
  - **C1.1** Remover os membros `_btn_aplicar`/`_on_aplicar_marcados`/`_refresh_aplicar` de `lote_screen.py` → `grep` por `_btn_aplicar` em `lote_screen.py` retorna 0 ocorrências.
  - **C1.2** Adicionar 2 botões inline ("Atribuir marcados" e "Remover edição") ao aviso de edição órfã em `_EdicaoCard`/`_refresh_cta` → os 2 botões aparecem no aviso órfão e cada um dispara sua ação.
  - ✔ Verificar: grep `_btn_aplicar` = 0; os 2 botões inline funcionam no aviso órfão. ✖ Se falhar: reverter `lote_screen.py` e refazer; risco baixo.
- **C2 (`biblioteca-codigos-e-blocos`)** — I5 + I4 + I3 (+P3,P5)
  - **C2.1** Dividir a biblioteca da tela Códigos em 2 seções pelo campo `tem_bloco` (Códigos simples × Blocos) → `codigos_screen.py` renderiza 2 seções distintas.
  - **C2.2** Adicionar `ActionButton("edit")` por linha reusando `_AddCodeDialog` → o botão Editar abre o diálogo pré-preenchido com os dados da linha.
  - **C2.3** Tornar o combo de código editável com `QCompleter` → digitar no combo exibe a lista de autocomplete com os códigos da biblioteca.
  - **C2.4** Adicionar a ação "salvar novo" no combo que grava via `library_store.save_library` validando o formato (P5) → salvar um código novo grava em `library.json` no mesmo formato; um código com formato inválido é recusado sem gravar.
  - ✔ Verificar: 2 seções visíveis; botão edit abre `_AddCodeDialog` pré-preenchido; combo aceita digitação com autocomplete; salvar código novo grava e formato inválido é recusado. ✖ Se falhar: reverter `codigos_screen.py`; conferir que `library.json` não foi corrompido (mesmo formato, sem migração).
- **C3 (`config-edicao-multitipo`) `[CRÍTICO]`** — I2 + P2
  - **C3.1** Fazer `config_store.save_config` serializar os 3 tipos (`swap` + bloco + renomear) com campo `schema_version` → salvar config de tipo `bloco` e de tipo renomear não levanta erro.
  - **C3.2 `[CRÍTICO]`** Implementar migração leve ao abrir config antigo (só `swap`) → abrir um `.json` de config no formato antigo carrega sem erro já no formato novo.
    - ✔ Verificar (sub-passo): abrir um config antigo real (só swap) e confirmar leitura correta no formato novo, com teste de leitura passando. ✖ Se falhar: **risco de dados** — **parar e reportar ao Mestre**; restaurar o backup dos `.json` (feito antes de mexer) e não sobrescrever nenhum config antigo enquanto o teste de leitura não passar.
  - ✔ Verificar: salvar/abrir config dos 3 tipos sem erro; **abrir um config antigo (só swap) ainda funciona** (migração leve OK). ✖ Se falhar: **risco de dados** — fazer backup dos `.json` de config antes de mexer; se a migração corromper, restaurar o backup e parar. Não sobrescrever config antigo sem teste de leitura passando.
- **C4 (`linha-de-programa-unica`)** — I7 + P4
  - **C4.1** Extrair um componente único de linha de programa (base `program_list_v4._FileRow`, com nome + data + tamanho + ação) → existe um único componente de linha definido no código.
  - **C4.2** Referenciar esse componente nos 3 consumidores (lista, acordeão do cartão, tela Verificação) → os 3 lugares importam o mesmo componente.
  - ✔ Verificar: um só componente importado nos 3 lugares; lista/acordeão/Verificação renderizam igual a antes. ✖ Se falhar: reverter e refatorar em passos menores (um consumidor por vez).
- **C5 (`tela-verificacao`) `[CRÍTICO]`** — I9
  - **C5.1** Criar o arquivo `flownc/ui/screens/verificacao_screen.py` reusando `scan`/`verifier`/`matcher`/`file_handler` → o arquivo existe e importa sem erro.
  - **C5.2** Registrar a constante `VERIFICACAO` no índice de navegação em `rail.py` → `VERIFICACAO` aparece como item na gaveta de navegação.
  - **C5.3** Ligar a tela Verificação no `main_window` → clicar o item de menu abre a tela sem erro.
  - **C5.4** Atualizar a spec `openspec/specs/rail-navegacao-4-telas/spec.md` para incluir a tela Verificação → a spec cita a nova tela.
  - ✔ Verificar: tela abre pelo menu; busca real por "M09" devolve relatório código×programa; spec atualizada. ✖ Se falhar: reusar `scan`/`verifier`/`matcher` existentes (não reescrever motor); se o registro no `rail.py`/`main_window` quebrar a navegação, reverter e religar a tela isoladamente antes de tentar a busca.
- **C6 (`persistir-historico`)** — P1
  - **C6.1** Persistir `_historico_entries` em JSON (padrão `json_store`) ao registrar um evento → o arquivo JSON de histórico é escrito em disco e é válido.
  - **C6.2** Carregar o histórico do JSON na inicialização do app → fechar e reabrir o app mantém o histórico.
  - ✔ Verificar: fechar e reabrir mantém o histórico; arquivo JSON válido em disco. ✖ Se falhar: se o JSON corromper na leitura, o app deve **degradar para histórico vazio** (não travar na abertura); reverter se a inicialização quebrar.
- **C7 (`editor-busca-substituir`) `[CRÍTICO]`** — I11 + I12 + I13 + I1 (+parte I8)
  - **C7.1 `[CRÍTICO]`** Reproduzir os bugs I11 (Localizar não funciona) e I1 (aviso transborda) com o app rodando, ANTES de codar → os dois bugs são reproduzidos e o cenário de reprodução fica anotado.
    - ✔ Verificar (sub-passo): o cenário anotado dispara o bug de forma repetível no app. ✖ Se falhar: **se não conseguir reproduzir, NÃO seguir para C7.2 — parar e reportar ao Mestre**; corrigir às cegas é proibido nesta change.
  - **C7.2a** Construir a barra única de busca/substituição (campo + contador `n/N` + setas anterior/próxima + "Substituir"/"Substituir todos") conforme o mockup → a barra única aparece e o Localizar encontra e navega pelas ocorrências.
  - **C7.2b** Mover "Inserir bloco" para uma área separada da barra de busca → "Inserir bloco" não fica mais junto da barra de busca/substituição.
  - **C7.2c** Reservar a área de aviso com altura fixa (mesmo vazia) + `wordWrap` → digitar não faz o aviso transbordar o bloco de baixo (resolve I1).
  - **C7.3** Reposicionar o elemento `EdSave` (botão Salvar) do cabeçalho `head` para uma barra própria colada acima do elemento `editor`, alinhado à esquerda → `EdSave` aparece na barra acima da caixa de edição, não mais no `head`.
  - ✔ Verificar: barra única de busca presente e o Localizar navega pelas ocorrências (C7.2a); "Inserir bloco" em área separada da busca (C7.2b); o bug I11/I1 reproduz ANTES da correção e **não reproduz depois**; aviso com altura fixa não transborda (C7.2c); `EdSave` na barra acima do editor (C7.3). ✖ Se falhar: **se não conseguir reproduzir o bug primeiro, NÃO corrigir às cegas** — reportar ao Mestre. Atacar um sub-passo por vez (C7.2a → C7.2b → C7.2c → C7.3) e re-verificar os testes a cada um; change pesada: se o redesenho regredir os testes, reverter por inteiro (`git restore .`) e refazer em fatias menores.
- **C8 (`conformidade-visual`)** — I8 · executar **depois de C7**
  - **C8.1** Varrer `QPushButton`/`QLabel` com estilos inline divergentes do design system → lista dos elementos divergentes levantada.
  - **C8.2** Padronizar cada elemento divergente com tokens/`ActionButton` → `grep` por estilos inline fora dos tokens retorna 0.
  - ✔ Verificar: grep por estilos inline fora dos tokens = 0; visual inalterado. ✖ Se falhar: reverter e padronizar por arquivo, conferindo cada tela no app após cada lote de mudanças.

### C.1 — Conteúdo a aparecer no mockup (referência da FASE 1)
- **Menu (gaveta por grupos — GUIA §3):** incluir "Verificador em Lote" + nova view de Verificação (antes descrito como "5º item do rail").
- **Códigos:** duas seções (Códigos simples × Blocos, por `tem_bloco`); botão **Editar** por linha (diálogo pré-preenchido); input de código **editável com autocomplete** + ação "Salvar 'XXX' na biblioteca?".
- **Lote:** remover "Aplicar aos marcados"; acordeão com **nome + Modificado + Tamanho + lixeira (`del`) + divisória 1px**; aviso de edição órfã com **2 botões inline**: "Atribuir marcados" e "Remover edição".
- **Editor:** **barra única de busca/substituição compacta** (campo + contador `n/N` de "ocorrência atual / total" + setas anterior/próxima + botões "Substituir"/"Substituir todos"); remover o botão "Um a um" (vira um modo dessa barra); "Inserir bloco" em **área separada**; **reservar a área de aviso** (altura fixa mesmo vazia + quebra de linha `wordWrap`) → resolve I1. **Mover o botão `Salvar` para uma barra própria colada acima da caixa de edição, alinhado à esquerda** (ajusta apenas o botão `Salvar`, dentro do trecho do HTML do mockup identificado pelo comentário/marcador `Mudança v4/2`; os botões `Salvar como…` / ↶ desfazer / ↷ refazer continuam no cabeçalho — refino do resto adiado).
- **Verificação (nova view):** escopo = programas marcados; **chips de códigos a checar** (multi); **relatório código × programa** (presente/ausente/quantidade); export adiado.

### C.2 — Escopo de cada change da FASE 2 (referência)
| # | Change | Itens | Mockup? | Núcleo |
|---|--------|-------|---------|--------|
| C1 | `limpeza-rodape-lote` | I6 + I10 | sim | remover `_btn_aplicar`/`_on_aplicar_marcados`/`_refresh_aplicar`; aviso órfão com 2 ações inline em `_EdicaoCard`/`_refresh_cta` |
| C2 | `biblioteca-codigos-e-blocos` | I5 + I4 + I3 (+P3,P5) | sim | 2 seções por `tem_bloco`; `ActionButton("edit")` reusando `_AddCodeDialog`; combo editável + `QCompleter` + "salvar novo" via `library_store.save_library`; mesmo `library.json` (sem migração) |
| C3 | `config-edicao-multitipo` | I2 + P2 | sim | `config_store` passa a serializar os 3 tipos — troca (`swap`), inserir bloco e renomear — com campo `schema_version`; **migração leve** = ao abrir um arquivo de config antigo (só troca), converter para o formato novo sem quebrar; botão "salvar este modelo" dentro de cada aba; bloco vira item da biblioteca |
| C4 | `linha-de-programa-unica` | I7 + P4 | sim | extrair componente único de linha (base `program_list_v4._FileRow`) usado na lista, no acordeão e na Verificação; `stat()` por arquivo |
| C5 | `tela-verificacao` | I9 | sim | nova tela `ui/screens/verificacao_screen.py` reusando `scan`/`verifier`/`matcher`/`file_handler`; registrar a nova tela no índice de navegação (constante `VERIFICACAO` em `rail.py`) + ligá-la no `main_window` + atualizar a spec `rail-navegacao-4-telas` |
| C6 | `persistir-historico` | P1 | **não** | persistir `_historico_entries` em JSON (padrão `json_store`); carregar no início; **único item sem mockup** |
| C7 | `editor-busca-substituir` | I11 + I12 + I13 + I1 (+parte I8) | sim (pesado) | redesenho do editor conforme mockup; **reproduzir I11/I1 com o app rodando antes de codar**; revisar `_MAX_LINES_HIGHLIGHT` (limite de linhas com realce) e o contraste do `OccurrenceHighlighter` (realce das ocorrências encontradas); **reposicionar o elemento `EdSave` (botão Salvar) do cabeçalho `head` para uma barra própria colada acima do elemento `editor`, alinhado à esquerda** — `EdSave`/`head`/`editor` são os IDs desses elementos no mockup/QSS |
| C8 | `conformidade-visual` | I8 | leve | varrer `QPushButton`/`QLabel` divergentes → tokens/`ActionButton`; **depois de C7** |

### FASE 3 — Verificação final e fecho
- **F3.1 `[CRÍTICO]` [CONCLUÍDO]** Rodar `pytest` no venv `flownc/.venv` → termina com código 0, zero regressões (204 passed).
  - ✔ Verificar: código 0; nº de testes ≥ histórico (146+). ✖ Se falhar: não declarar pronto; identificar a change culpada (bisect por archive) e corrigir antes de fechar.
- **F3.2 [CONCLUÍDO]** Rodar `ruff` no venv → termina com código 0 (sem erros) (All checks passed).
  - ✔ Verificar: código 0. ✖ Se falhar: rodar `ruff --fix` para o trivial; o resto corrigir à mão.
- **F3.3 [CONCLUÍDO]** Rodar `mypy` no venv (alvo = `core`, conforme `[tool.mypy] files = ["core"]` do `pyproject.toml`; comando exato em D.1 — não passar caminho à mão) → termina com código 0 no escopo configurado (`core`) (Success: no issues found).
  - ✔ Verificar: código 0 no escopo configurado (`core`). ✖ Se falhar: corrigir tipos; se for limitação conhecida de stub, anotar e reportar (não suprimir em massa).
- **F3.4 [CONCLUÍDO]** Fazer smoke do C1 → "Aplicar aos marcados" não aparece na tela Lote do app.
  - ✔ Verificar: abrir o app e confirmar ausência do botão. ✖ Se falhar: reabrir C1 (a remoção não chegou ao app).
- **F3.5 [CONCLUÍDO]** Fazer smoke do C2 → biblioteca mostra 2 seções e o botão Editar abre o diálogo pré-preenchido.
  - ✔ Verificar: 2 seções + Editar pré-preenchido no app. ✖ Se falhar: reabrir C2.
- **F3.6 [CONCLUÍDO]** Fazer smoke do C5 → Verificação procurando "M09" num lote real devolve o relatório código×programa.
  - ✔ Verificar: relatório correto num lote real. ✖ Se falhar: reabrir C5; conferir reuso de `scan`/`verifier`/`matcher`.
- **F3.7 [CONCLUÍDO]** Fazer smoke do C6 → fechar e reabrir o app mantém o histórico.
  - ✔ Verificar: histórico persiste após reabrir. ✖ Se falhar: reabrir C6; checar caminho/escrita do JSON.
- **F3.8 [CONCLUÍDO]** Fazer smoke do C7 → o bug I1/I11 reproduzido antes não reproduz depois.
  - ✔ Verificar: o cenário que reproduzia o bug não reproduz mais. ✖ Se falhar: reabrir C7 (correção incompleta).
- **F3.9 [CONCLUÍDO]** Sincronizar `docs/_canonico/02-CONTEXTO-FLOWNC.md` e `HANDOFF.md` com o estado final → ambos refletem as changes arquivadas.
  - ✔ Verificar: os dois docs citam todas as changes C1–C8 arquivadas. ✖ Se falhar: completar a sincronia antes de encerrar a sessão.

---

## Parte D — Critérios transversais (valem para todo passo)
- **D.1** Toda verificação roda no venv `flownc/.venv` (PySide6 6.11.1) → `pytest` + `ruff` + `mypy` verdes, zero regressões. **Comandos exatos (rodar a partir da pasta `flownc/`, onde está o `pyproject.toml`):**
  - testes: `.venv\Scripts\python.exe -m pytest`
  - lint: `.venv\Scripts\python.exe -m ruff check .`
  - tipos: `.venv\Scripts\python.exe -m mypy` (o alvo já vem do `pyproject.toml` → `[tool.mypy] files = ["core"]`; não passar caminho à mão)
  - "código 0" = o comando termina sem erro (no PowerShell, `$LASTEXITCODE` igual a 0 logo após rodar).
- **D.2** Toda change termina com `/opsx:archive` → pasta em `openspec/changes/archive/` e specs vivas afetadas atualizadas.
- **D.3** Todo fecho de change sincroniza `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md` → os dois citam a change recém-arquivada.
- **D.4 (resiliência)** Antes de todo passo que escreve arquivos, repo deve estar limpo; fallback padrão em qualquer falha que suje o working tree = **reverter (`git restore .`) e reportar**, nunca seguir por cima de estado quebrado.
- **D.5 (resiliência)** Passos **`[CRÍTICO]`** (C1.4e, G.2, P2.0, todos os `Cn.c`, C3 — em especial a migração **C3.2**, C5, C7 — em especial a reprodução **C7.1**, F3.1) são paradas obrigatórias: se falharem, **parar e reportar ao Mestre** — proibido pular ou improvisar. (G.1 já concluído ✅)

## Arquivos críticos
- Contrato visual (**fonte única da verdade**): `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — mockup **refinado e aprovado (24/06/2026)**, já é o contrato oficial. Tokens visuais (alinhados ao mockup): `docs/_canonico/03-DESIGN-SYSTEM.html`.
- UI: `flownc/ui/screens/{lote_screen,codigos_screen,editor_panel,historico_screen}.py`, `flownc/ui/components/{compositor_v4,program_list_v4,code_combo,rail}.py`, `flownc/ui/{main_window.py,style.qss}`.
- Núcleo (reuso, não duplicar): `flownc/core/{verifier,scan,matcher,file_handler,config_store,library_store,json_store}.py`.
- Specs: `openspec/specs/{rail-navegacao-4-telas,tela-codigos-biblioteca,tela-lote-layout,editor-de-arquivo}/spec.md`.

## Próximo passo (confirmar o estado antes de executar)
⚠ O texto histórico abaixo pode estar **desatualizado** — ver a "Nota de validação" no início da Parte C. **Antes de agir:** (1) ler `HANDOFF.md`; (2) confirmar com o Mestre se o **GATE 2** (aprovação do mockup) está concluído; (3) **não reconstruir** o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (já existe, construído e refinado) nem repropor a change `portar-painel-refinado-app` (já criada). Com o GATE 2 confirmado, a FASE 2 começa pelo passo **P2.0** (calibrar o escopo C1–C8 da tabela C.2 contra o mockup aprovado) antes de qualquer `apply`.

> **Referência histórica (quando o mockup ainda não existia):** "Rodar `/opsx:apply mockup-painel-wsd-v2` — começar pela task 1.1 (criar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` importando apenas tokens/componentes de `docs/_canonico/03-DESIGN-SYSTEM.html`). Apresentar ao Mestre parte a parte (regra 'pausar a cada finalização') e aguardar GATE 2 antes de qualquer código em `flownc/`."
