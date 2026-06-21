# Marca FlowNC — Ativo Oficial

> **ATIVO OFICIAL DA MARCA.** Os arquivos desta pasta são a **única** representação
> válida da logomarca FlowNC. Toda reprodução (telas, documentos, landing, ícones)
> **deriva daqui** — copiada, nunca refeita.

## Proibido
- ❌ Recriar a logo por IA.
- ❌ Redesenhar, vetorizar ou refazer em HTML/CSS.
- ❌ Alterar proporções, tipografia, espaçamentos ou cores.
- ❌ "Aproximar visualmente". A reprodução deve ser **exata**, copiada deste ativo.

## Regra para agentes
Antes de exibir a logo em qualquer tela, componente, dashboard, landing ou
documentação: **copie o ativo desta pasta** (arquivo ou o `data:` de
`logo_flownc.b64.txt`). **Nunca** gere, reinterprete ou aproxime uma nova versão da marca.

## Como usar
- **Web/HTML:** `logo_flownc.svg`, ou `<img src="logo_flownc.png">`, ou o data URI de
  `logo_flownc.b64.txt` (auto-contido, não depende de caminho).
- **App (PySide6):** `logo_flownc.png`.
- **Ícone de janela / EXE / favícon:** `flownc.ico`. Só a marca de velocidade: `marca_velocidade.png`.
- A logo é colorida e funciona sobre **fundo escuro (preferencial)** e claro; o PNG é transparente.

## Tokens (medidos da arte — não chutados)
| Token | Valor |
|---|---|
| Fundo da arte | `#090911` |
| "Flow" — gradiente azul | `#1B4DC0` → `#57B3FC` |
| "NC" — gradiente laranja | `#C15511` → `#FA943A` |
| Barras (3, velocidade) | `#194AB5` → `#56B4F9` |
| Proporção (L × A) | 6,45 : 1 |
| Master | 1200 × 186 px |
| Área de proteção | altura de uma letra (~1/3 da altura total) |
| Largura mínima de uso | 110 px |

> Estes são os tokens da **logomarca** (cores da própria arte). A paleta de
> **interface** do produto (ação = laranja `#E85D04`) está no design system —
> não confundir as duas coisas.

## Origem e regeneração
- **Arte aprovada (fonte única):** `docs/logo/logo FlowNC.jpeg`.
- **Como o ativo é gerado:** derivado **pixel-a-pixel**, sem redesenho — o fundo escuro
  é removido por **distância de cor** e o "halo" das bordas é desfeito recuperando a cor
  pura da letra. O resultado são os pixels da arte aprovada.
- **Regerar** (quando a arte mudar): `flownc/.venv/Scripts/python.exe flownc/tools/gera_brand.py`.

## Arquivos
| Arquivo | O que é |
|---|---|
| `logo_flownc.png` | Master transparente em alta resolução (lossless). |
| `logo_flownc.svg` | SVG que **embute** a imagem (formato .svg, fiel, escala junto). |
| `logo_flownc.b64.txt` | Data URI base64 do PNG (uso inline). |
| `marca_velocidade.png` | Só as 3 barras (favícon / tamanhos pequenos). |
| `flownc.ico` | Ícone multi-tamanho. |
| `tokens.json` | Os tokens acima em JSON. |
| `_preview_validacao.png` | Painel de conferência (original × gerado × diff). Não é asset de produção. |
