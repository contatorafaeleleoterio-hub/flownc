# Decisoes

## Decisões do roadmap de produto

| ID | Decisão |
| --- | --- |
| `#1` | Não há varredura/contagem automática no painel principal: contagem é função do editor integrado (varredura sob demanda). _Supera a decisão anterior de varredura prévia em segundo plano._ |
| `#2` | A ação separada `Retirar` foi **descartada**: remoção de código é feita por substituição-por-vazio no mesmo fluxo de regras. A remoção limpa espaços e apaga a linha se ela ficar vazia. |
| `#3` | Implementar a nova interface em fases (OpenSpec), atacando primeiro a fundação visual, depois layout/painéis, depois editor/limpeza/entrega. |
| `#4` | Adotar biblioteca de códigos orientada a catálogo, com migração do perfil atual. |
| `#5` | Publicar o editado **direto na pasta de trabalho (in-place), SEM backup**, com troca atômica e dupla conferência SHA-256. A fonte de verdade dos originais é o PC do programador; o Histórico é só registro (não há "restaurar"). _Supera a decisão anterior de backup versionado._ **⚠ Premissa revista em 04/08/2026 — decisão mantida, risco reclassificado:** quando `#5` foi tomada, "substituir código" era entendida como uma operação entre outras. O relato primário mostrou que ela é **a ação central e mais usada do produto** (`14` §3.4), e que a **ausência de rastro é a causa direta** da revisão manual exaustiva que o produto promete eliminar (`13` §2.4, §8.1). Consequências: (a) a fronteira do risco é a **gravação**, não a execução na máquina; (b) "restaurar do PC do programador" custa reprocessamento no CAM **e apaga todas as demais edições do lote** — na prática ninguém volta; (c) qualquer revisão futura desta decisão parte daqui, não da premissa antiga. |

## Decisões de design (mockup-contrato refinado aprovado — 2026-06-24)

> O contrato visual e comportamental é **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (refinado aprovado 24/06/2026). Ele **supera** todos os mockups anteriores (v2, v4 de 11/06, 3 colunas), que ficam só como histórico em `_descarte/`. Onde qualquer doc divergir dele, **o mockup vence**.

| ID | Decisão |
| --- | --- |
| `#6` | Design de referência único: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. Tudo o que precede (v2, v4 de 11/06, conceitos de 2/3 colunas) está **descartado** (só histórico em `_descarte/`). |
| `#7` | Navegação por **gaveta lateral retrátil** (`.sbnav`), princípio "lugares, não modos". Telas ativas no contrato: **Painel · Edições em Lote · Editor 2D · Verificador em Lote**; as ferramentas futuras (Calc. Massa/Trig./Parâmetros, Conversão, Biblioteca ISO/Tabelas/Materiais/Roscas) aparecem **desabilitadas ("em breve")**. _(Desde 2026-06-26 o app carrega o próprio contrato HTML — as 4 telas são as do contrato; ver `#A1`. A antiga navegação Lote/Editor/Códigos/Histórico só existe no fallback Qt.)_ |
| `#8` | Tela **Edições em Lote**: editor de lote no topo central com **quatro abas** (Substituir · Inserir · Renomear · Remover) e CTA **"Executar"** (edições ficam planejadas como **chips na linha de cada programa** até Executar). Foco no programa, não na alteração. |
| `#9` | Conferência com **números reais** (varredura simula o mesmo encadeamento da publicação) → publicação **in-place, sem backup**, + dupla conferência SHA-256. O CTA de conferir nunca grava. **Verificação = tela própria** (Verificador em Lote). |
| `#10` | **Barra superior** (`.topbar`, 54px) em todas as telas: marca + título da tela + caminho (breadcrumb) + chip da pasta lembrada + ações de ícone. NÃO há seletor de configuração nem chip de backup no topo — a configuração ("Salvar modelo") mora no painel de lote e o app não usa backup. |
| `#11` | Design 100% por tokens (`theme.py` + QSS central, espelhando `03-DESIGN-SYSTEM.html`); paleta "Precisão Laranja" (laranja `#E85D04` = ação); tipografia IBM Plex Sans/Mono embutida, fallback Segoe UI/Consolas. |
| `#12` | O editor por arquivo salva **direto, sem backup** (proposital, para ajuste manual rápido, com Desfazer); a publicação em lote **também grava in-place, sem backup** (decisão `#5`). |
| `#13` | **Cor das ações (atualizado ao contrato 2026-06-24):** ação principal = laranja `#E85D04` (`--accent`); secundária/neutra = slate. O botão **"Adicionar programa"** (`.btn-addprog`) é **fantasma neutro** (superfície + borda), **não azul** — a exceção anterior do azul `#2563EB` foi **descartada** pelo contrato. O azul da marca (`--brand-blue #2E6BE6`) só aparece em **anel de foco**, não como preenchimento de ação. |
| `#14` | **Renomear programa (2026-06-15):** 3º tipo de edição do lote — muda o **nome do arquivo no disco** (extensão preservada, conteúdo intocado), **1 programa por vez**, formato prefixo+nº com auto-incremento e auto-desmarcar. Nomes finais repetidos = conflito que **bloqueia a publicação**. Core `flownc/core/rename_file.py` renomeia em duas fases (tudo-ou-nada; suporta troca circular). Change OpenSpec `renomear-programa-lote` arquivada. |
| `#15` | **★ Fidelidade visual obrigatória (2026-06-25 — inegociável):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato `01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `03`/`04`**. **"Port aproximado" é proibido:** divergência de layout, espaçamento, cor, tipografia, componente, estado ou comportamento é **defeito a corrigir contra o contrato/DS**, não variação aceitável. Conferir **item a item** antes de fechar qualquer tarefa visual; ao mudar o contrato, re-sincronizar o app na mesma leva. _(Motivo: o painel chegou ao app como "port aproximado" de 24/06 e o contrato foi refinado depois — o app passou a divergir do contrato.)_ |

## Decisões de arquitetura da interface

| ID | Decisão |
| --- | --- |
| `#A1` | **Web UI embarcada — padrão desde 2026-06-26.** A interface real é o contrato HTML `01-PAINEL-CONTRATO-VISUAL.html` carregado em `QWebEngineView` (`flownc/ui/web_shell.py`) e ligado ao Python por `QWebChannel` (ponte `flownc/ui/web_bridge.py`, `FlowNCBridge`). O `main.py` abre essa UI por padrão. **Motivo:** o contrato já era o desenho aprovado e fiel; renderizá-lo direto elimina o "port aproximado" para QSS (origem da dívida do item `#15`) e mantém uma única fonte visual. Contrato da ponte em `07-ARQUITETURA.md`. |
| `#A2` | **UI Qt nativa = fallback temporário.** A antiga UI em widgets (`main_window.py` + `screens/` + `components/`) só abre com `FLOWNC_WEB_UI=0`; fica como rede de segurança coberta por testes de fumaça e **será removida no Gate 7**. Não recebe novas features. |
| `#A3` | **Toda mudança de interface nasce no HTML** (que é o app) e depois reflete na documentação. Editar QSS/widgets para mudar a UI está descartado. |

## Decisões do rebrand FlowNC

- Nome de exibição adotado: `FlowNC`.
- Nome técnico/distribuição adotado: `FlowNC`.
- Nome de pacote/projeto adotado: `flownc`.
- Manter a pasta-raiz `Sistema_verificador_codigos_cnc/` para preservar referências externas já em uso.
- Não apagar histórico de imediato: mover o obsoleto para `_descarte/`.

## Decisões de marketing e distribuição

| ID | Decisão |
| --- | --- |
| `#15` | A landing page do FlowNC vive dentro do próprio repositório na pasta `site/` por simplicidade (deploy futuro independente é possível sem refatorar). |
| `#16` | **★ Posicionamento de mercado (12/07/2026 — vinculante):** a categoria comercial oficial do FlowNC é **"Editor CNC"**. A **edição em lote** é o **diferencial competitivo**, **não** a categoria. O termo **"Editor CNC em lote"** (e variantes "editor em lote" / "editor de G-code em lote" como rótulo de categoria) está **descontinuado** — a pesquisa provou que essa categoria não existe no mercado (volume de busca zero). Todo texto voltado ao cliente (copy, meta, tagline, pitch) deve nomear a categoria como "Editor CNC" e tratar "edição em lote" como feature/diferencial. Fonte: `docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md`; âncora canônica em `02-CONTEXTO-FLOWNC.md` (§ Posicionamento Oficial de Mercado). |
| `#17` | **★ Slogan oficial da marca (19/07/2026 — vinculante, decisão do Mestre):** a frase-assinatura do FlowNC é **"Edição de múltiplos programas, sem medo de errar."** Usar como slogan em qualquer peça (vídeo, site, redes, material impresso), sempre acompanhando — nunca substituindo — a categoria "Editor CNC" (`#16`). **Supera** a tagline anterior "Edite múltiplos programas em poucos cliques." (15/07/2026). Primeira aplicação: cartela de abertura do VIDEO-01 da LP v4. Registro espelhado em `docs/marketing/01-COPY-PAGINA.md` §0. |


## Decisões de produto derivadas da descoberta de 04/08/2026

> Origem: sessão de descoberta com o Mestre (operador CNC em atividade) em 03–04/08/2026, consolidada em `14-ROTINA-REAL-DO-OPERADOR.md`. Estas decisões **superam** qualquer entendimento anterior sobre como o trabalho acontece.

| ID | Decisão |
| --- | --- |
| `#18` | **★ O trabalho do operador não é linear (vinculante).** São **seis caminhos disparados por evento** — A (nada a fazer) · B (correção pontual) · C (conferência dirigida) · D (realinhamento de ferramentas) · E (mudança de máquina) · F (fila magazinada). Proibido descrever, especificar ou desenhar o produto como um fluxo único de passos ordenados. Nenhuma estrutura de UI pode assumir que o usuário está a caminho de publicar: os caminhos A, B e C são **conclusões legítimas**. Fonte: `14` §2. |
| `#19` | **★ Ferramenta agnóstica de fabricante (vinculante).** Toda função que **gere ou interprete** código expõe seu formato como **dado editável pelo usuário**, não como constante compilada. Um código e sua função não são os mesmos entre comandos (Fanuc, Siemens, Haas, Mazak, Heidenhain); formato fixo é **impeditivo total** para usuários de outro comando, não limitação menor. Não confundir com tradução entre dialetos, que segue fora de escopo (`06-PRD.md`). Fonte: `14` §7.7. |
| `#20` | **Montagem de sequência entra no catálogo como função aprovada e não implementada** (`12-FUNCOES-DO-SISTEMA.md` #12). Gera o programa de chamada de subprogramas (`M198 P____` no Fanuc) que hoje o operador digita à mão, linha por linha, no painel da máquina. É a **única função que elimina uma tarefa inteira** em vez de acelerá-la. Sujeita a `#19`. Fonte: `14` §7. |
| `#21` | **O Bloco de Notas não é vilão (vinculante para produto e comunicação).** Ele é costume estabelecido e ninguém se importa de usá-lo; o que falta é operação em lote e flexibilidade de formato. A **familiaridade é requisito do produto** — substitui-se o esforço, não o hábito. Proibido posicionar o FlowNC como libertação de uma ferramenta odiada. Fonte: `14` §2.5. |
| `#22` | **O objetivo de quem compra é máquina não parada, em qualquer horário** — não produção fora do expediente. Proibido usar "produção fora do turno", "rodar a noite inteira" ou "erro noturno" como justificativa de valor em qualquer texto. Fonte: `14` §6.1. |
