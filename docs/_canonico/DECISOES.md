# Decisoes

## Decisões do roadmap de produto

| ID | Decisão |
| --- | --- |
| `#1` | Não há varredura/contagem automática no painel principal: contagem é função do editor integrado (varredura sob demanda). _Supera a decisão anterior de varredura prévia em segundo plano._ |
| `#2` | A ação separada `Retirar` foi **descartada**: remoção de código é feita por substituição-por-vazio no mesmo fluxo de regras. A remoção limpa espaços e apaga a linha se ela ficar vazia. |
| `#3` | Implementar a nova interface em fases (OpenSpec), atacando primeiro a fundação visual, depois layout/painéis, depois editor/limpeza/entrega. |
| `#4` | Adotar biblioteca de códigos orientada a catálogo, com migração do perfil atual. |
| `#5` | Publicar o editado **direto na pasta de trabalho (in-place), SEM backup**, com troca atômica e dupla conferência SHA-256. A fonte de verdade dos originais é o PC do programador; o Histórico é só registro (não há "restaurar"). _Supera a decisão anterior de backup versionado._ |

## Decisões de design (mockup v4 aprovado — 2026-06-11)

> O **v4 (`mockups/FlowNC_painel_final_aprovado.html`) é o único contrato visual válido.** Ele **supera o v2**
> e o conceito de 2 colunas dinâmicas. Mockups anteriores (3 colunas, v2) ficam só como histórico
> em `_descarte/`. Descrição completa: `docs/CONTEXTO-IA.md`.

| ID | Decisão |
| --- | --- |
| `#6` | Design de referência único: `mockups/FlowNC_painel_final_aprovado.html` (o v4 aprovado). v2 e o conceito de 3 colunas estão **descartados** (só histórico). |
| `#7` | Navegação por **4 telas fixas num rail** (Lote · Editor · Códigos · Histórico) — "lugares, não modos". Substitui o layout de 2 colunas dinâmicas do v2. |
| `#8` | Tela Lote: compositor com **três abas** ("Trocar código", "➕ Inserir bloco" e "✎ Renomear programa") e **um único** `+ Adicionar ao lote`; lote de edições como lista única de cartões numerados. |
| `#9` | Conferência com **números reais** num modal (varredura simula o mesmo encadeamento da publicação) → publicação **in-place, sem backup**, + dupla conferência SHA-256. CTA "Conferir lote" nunca grava. |
| `#10` | **Topo global** enxuto em todas as telas: marca **FlowNC · Editor de Lotes** + botão **🛈 Anotações**. NÃO há seletor de configuração nem chip de backup no topo — a configuração mora no painel "Editar Lote" e o app não usa backup. |
| `#11` | Design 100% por tokens (`theme.py` + QSS central); paleta "Precisão Laranja" (laranja `#E85D04` = ação); tipografia IBM Plex Sans/Mono embutida, fallback Segoe UI/Consolas. |
| `#12` | O editor por arquivo salva **direto, sem backup** (proposital, para ajuste manual rápido, com Desfazer); a publicação em lote **também grava in-place, sem backup** (decisão `#5`). |
| `#13` | **Exceção pontual à Regra de Ouro de cor (2026-06-15):** só o botão/CTA **"+ Adicionar programa"** leva o **azul da marca** (`COLOR_BRAND_ACTION = #2563EB`, wordmark). O resto do painel mantém a regra: laranja `#E85D04` = ação principal, slate `#2B3A4A` = ação secundária. "Adicionar código" (tela Códigos) permanece slate. Não estender o azul a outros elementos sem nova decisão. |
| `#14` | **Renomear programa (2026-06-15):** 3º tipo de edição do lote — muda o **nome do arquivo no disco** (extensão preservada, conteúdo intocado), **1 programa por vez**, formato prefixo+nº com auto-incremento e auto-desmarcar. Nomes finais repetidos = conflito que **bloqueia a publicação**. Core `flownc/core/rename_file.py` renomeia em duas fases (tudo-ou-nada; suporta troca circular). Change OpenSpec `renomear-programa-lote` arquivada. |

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

