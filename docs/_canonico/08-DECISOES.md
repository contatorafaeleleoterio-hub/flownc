# Decisoes

## Decisões do roadmap de produto

| ID | Decisão |
| --- | --- |
| `#1` | Não há varredura/contagem automática no painel principal: contagem é função do editor integrado (varredura sob demanda). _Supera a decisão anterior de varredura prévia em segundo plano._ |
| `#2` | A ação separada `Retirar` foi **descartada**: remoção de código é feita por substituição-por-vazio no mesmo fluxo de regras. A remoção limpa espaços e apaga a linha se ela ficar vazia. |
| `#3` | Implementar a nova interface em fases (OpenSpec), atacando primeiro a fundação visual, depois layout/painéis, depois editor/limpeza/entrega. |
| `#4` | Adotar biblioteca de códigos orientada a catálogo, com migração do perfil atual. |
| `#5` | Publicar o editado **direto na pasta de trabalho (in-place), SEM backup**, com troca atômica e dupla conferência SHA-256. A fonte de verdade dos originais é o PC do programador; o Histórico é só registro (não há "restaurar"). _Supera a decisão anterior de backup versionado._ |

## Decisões de design (mockup-contrato refinado aprovado — 2026-06-24)

> O contrato visual e comportamental é **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (refinado aprovado 24/06/2026). Ele **supera** todos os mockups anteriores (v2, v4 de 11/06, 3 colunas), que ficam só como histórico em `_descarte/`. Onde qualquer doc divergir dele, **o mockup vence**.

| ID | Decisão |
| --- | --- |
| `#6` | Design de referência único: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. Tudo o que precede (v2, v4 de 11/06, conceitos de 2/3 colunas) está **descartado** (só histórico em `_descarte/`). |
| `#7` | Navegação por **gaveta lateral retrátil** (`.sbnav`), princípio "lugares, não modos". Telas ativas no contrato: **Painel · Edições em Lote · Editor 2D · Verificador em Lote**; as ferramentas futuras (Calc. Massa/Trig./Parâmetros, Conversão, Biblioteca ISO/Tabelas/Materiais/Roscas) aparecem **desabilitadas ("em breve")**. _(O app atual ainda usa Lote/Editor/Códigos/Histórico → dívida de sincronia com o contrato.)_ |
| `#8` | Tela **Edições em Lote**: editor de lote no topo central com **quatro abas** (Substituir · Inserir · Renomear · Remover) e CTA **"Executar"** (edições ficam planejadas como **chips na linha de cada programa** até Executar). Foco no programa, não na alteração. |
| `#9` | Conferência com **números reais** (varredura simula o mesmo encadeamento da publicação) → publicação **in-place, sem backup**, + dupla conferência SHA-256. O CTA de conferir nunca grava. **Verificação = tela própria** (Verificador em Lote). |
| `#10` | **Barra superior** (`.topbar`, 54px) em todas as telas: marca + título da tela + caminho (breadcrumb) + chip da pasta lembrada + ações de ícone. NÃO há seletor de configuração nem chip de backup no topo — a configuração ("Salvar modelo") mora no painel de lote e o app não usa backup. |
| `#11` | Design 100% por tokens (`theme.py` + QSS central, espelhando `03-DESIGN-SYSTEM.html`); paleta "Precisão Laranja" (laranja `#E85D04` = ação); tipografia IBM Plex Sans/Mono embutida, fallback Segoe UI/Consolas. |
| `#12` | O editor por arquivo salva **direto, sem backup** (proposital, para ajuste manual rápido, com Desfazer); a publicação em lote **também grava in-place, sem backup** (decisão `#5`). |
| `#13` | **Cor das ações (atualizado ao contrato 2026-06-24):** ação principal = laranja `#E85D04` (`--accent`); secundária/neutra = slate. O botão **"Adicionar programa"** (`.btn-addprog`) é **fantasma neutro** (superfície + borda), **não azul** — a exceção anterior do azul `#2563EB` foi **descartada** pelo contrato. O azul da marca (`--brand-blue #2E6BE6`) só aparece em **anel de foco**, não como preenchimento de ação. |
| `#14` | **Renomear programa (2026-06-15):** 3º tipo de edição do lote — muda o **nome do arquivo no disco** (extensão preservada, conteúdo intocado), **1 programa por vez**, formato prefixo+nº com auto-incremento e auto-desmarcar. Nomes finais repetidos = conflito que **bloqueia a publicação**. Core `flownc/core/rename_file.py` renomeia em duas fases (tudo-ou-nada; suporta troca circular). Change OpenSpec `renomear-programa-lote` arquivada. |
| `#15` | **★ Fidelidade visual obrigatória (2026-06-25 — inegociável):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato `01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `03`/`04`**. **"Port aproximado" é proibido:** divergência de layout, espaçamento, cor, tipografia, componente, estado ou comportamento é **defeito a corrigir contra o contrato/DS**, não variação aceitável. Conferir **item a item** antes de fechar qualquer tarefa visual; ao mudar o contrato, re-sincronizar o app na mesma leva. _(Motivo: o painel chegou ao app como "port aproximado" de 24/06 e o contrato foi refinado depois — o app passou a divergir do contrato.)_ |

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

