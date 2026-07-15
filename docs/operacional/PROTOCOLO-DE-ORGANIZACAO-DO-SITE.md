# PROTOCOLO — Organização do site (produção / refino / versões) e docs de copy por seção

> **Gatilho:** o Mestre diz **"organizar o site"**, **"organizar a pasta do site"**, **"sincronizar a arquitetura do site"** ou **"atualizar as pastas do site"**.
>
> **O que ele faz:** roda um único procedimento **idempotente** — se a estrutura de pastas/documentos **não existe**, ele **cria e organiza**; se **já existe**, ele **verifica, corrige e reporta divergências**. Nunca destrói: move com `git mv`, nunca `rm`.
>
> **Por que existe:** separar com clareza o que está **no ar** (contrato real, intocável direto), o que está **em refino** (cópia de trabalho que amadurece até ser promovida) e o **histórico** (versões antigas, arquivo morto). Mesma lógica do painel (`docs/_canonico/` = produto no ar). Mais um documento de copy **por seção**, com o **racional** de cada texto e imagem, para correção cirúrgica.

---

## 0. Vocabulário (3 estados — prática de mercado)

| Estado | Analogia de mercado | No FlowNC |
|---|---|---|
| **Produção / canônico** | Ambiente de produção — ninguém edita direto | A **raiz** de `docs/site/` (o que o Cloudflare publica) e o espelho `docs/marketing/site-no-ar/` |
| **Em refino** | Staging / homologação — cópia de trabalho até promover | `docs/site/_refino/` e o espelho `docs/marketing/site-em-refino/` |
| **Versões** | Arquivo / releases antigas | `docs/site/_versoes/` (não se consulta, nunca interrompe) |
| **Racional por seção** | ADR (Architecture Decision Record) — guarda o *porquê*, não só o *o quê* | Um arquivo por seção, campo **Racional** |

**Promoção** = quando o Mestre aprova, o conteúdo de _refino_ substitui o de _produção_. É a única forma de mexer no que está no ar (ver `PROTOCOLO-DE-DEPLOY-SITE.md`).

---

## 1. ⚠️ Regras invioláveis (ler antes de mover qualquer coisa)

1. **NUNCA mover os arquivos da raiz de `docs/site/`.** O Cloudflare Pages publica a raiz (`index.html`, `mobile.html`, `style.css`, `js/`, `functions/`, `assets/`, `wrangler.toml`). Tirar qualquer um da raiz **derruba o site no ar**. "Canônico" aqui é uma **regra escrita**, não uma pasta — a raiz permanece onde está.
2. **Subpastas de `docs/site/` com prefixo `_`** (`_refino/`, `_versoes/`) o Cloudflare até sobe como arquivos estáticos, mas são **inertes** (não são a página servida). O `_` sinaliza "não é produção".
3. **Só `git mv`, nunca apagar.** Toda reorganização preserva histórico.
4. **Texto do site continua saindo do contrato** `docs/marketing/01-COPY-PAGINA.md` + os espelhos por seção. Proibido editar HTML de produção direto (ver §5 do fluxo).
5. Em dúvida sobre qual arquivo é "o que está no ar", conferir em `PROTOCOLO-DE-DEPLOY-SITE.md` §0.

---

## 2. Estrutura-alvo

### 2.1 Código — `docs/site/`
```
docs/site/
├── LEIA-ME.md              ← declara: "a RAIZ é produção/canônico; não editar direto"
├── index.html  mobile.html  style.css  js/  functions/  assets/  wrangler.toml
│                           ← PRODUÇÃO (canônico — intocável direto, promoção só via deploy)
├── _refino/                ← cópia de trabalho da PRÓXIMA página (hoje: a v3 storytelling)
│   └── index.html + assets/ ...
└── _versoes/               ← arquivo morto
    ├── v2/                 ← página anterior
    └── rascunhos/          ← a.html b.html c.html d.html _preview-*.html etc.
```

### 2.2 Documentos — `docs/marketing/`
```
docs/marketing/
├── 00-LEIA-ME.md           ← índice + fluxo (já existe; atualizar)
├── 01-COPY-PAGINA.md       ← VISÃO GERAL + changelog (continua sendo o contrato-mãe)
├── site-no-ar/             ← ESPELHO da página em produção — 1 arquivo por seção
│   ├── 00-INDICE.md        ← lista as seções e a qual bloco/âncora do HTML cada uma corresponde
│   ├── 01-<secao>.md
│   ├── 02-<secao>.md
│   └── ...
└── site-em-refino/         ← ESPELHO da página em refino — mesma lógica, numeração própria
    ├── 00-INDICE.md
    └── NN-<secao>.md
```

**Numeração espelhada (a melhoria-chave):** dentro de cada espelho, o número do arquivo = a ordem do bloco no HTML. Assim "corrige a seção 03" aponta, sem ambiguidade, para `03-*.md` **e** para o 3º bloco daquele HTML. O `00-INDICE.md` amarra `NN → id/âncora do HTML`. Produção e refino podem ter **contagens diferentes de seções** (são versões diferentes da página — o refino está convergindo para substituir a produção); cada espelho usa a ordem do seu próprio HTML.

---

## 3. Modo de operação (idempotente — execute em ordem)

**Fase A — Detectar.** Verifique o que já existe:
- `docs/site/LEIA-ME.md`, `docs/site/_refino/`, `docs/site/_versoes/` existem?
- `docs/marketing/site-no-ar/` e `site-em-refino/` existem e têm `00-INDICE.md`?
- Onde está hoje a página em refino (ex.: `docs/site/v3/`) e as versões antigas (`docs/site/v2/`, `a/b/c/d.html`, `_preview-*.html`)?

**Fase B — Criar o que falta.**
- Criar `docs/site/LEIA-ME.md` (regra da §1.1) se não existir.
- `git mv` da página em refino para `docs/site/_refino/` (ex.: `git mv docs/site/v3 docs/site/_refino`). Atualizar referências que apontavam pro caminho antigo (ledger `MELHORIAS-LEDGER.md`, doc do pipeline 19, `HANDOFF.md`).
- `git mv` das versões antigas para `docs/site/_versoes/` (`docs/site/v2` → `docs/site/_versoes/v2`; rascunhos soltos → `docs/site/_versoes/rascunhos/`).
- Criar as pastas de docs e os `00-INDICE.md`.

**Fase C — Popular os espelhos de seção (só onde faltar).**
- Para **produção**: percorrer o HTML no ar (`docs/site/index.html`), bloco a bloco, e gerar `docs/marketing/site-no-ar/NN-<secao>.md` fiel (usar o template §4). Fonte do texto/racional: `01-COPY-PAGINA.md` + `04-PESQUISA-PAGINA-VENDAS.md`.
- Para **refino**: mesmo processo sobre `docs/site/_refino/index.html`.
- Preencher `00-INDICE.md` com o mapa `NN → id/âncora`.

**Fase D — Verificar e corrigir (quando a estrutura já existe).**
- **Sincronia texto:** cada `NN-*.md` de `site-no-ar/` bate com o texto do bloco correspondente no HTML de produção? Divergência → **corrigir o doc** para refletir o que está no ar (o espelho nasce 100% fiel; ele documenta a realidade, não a substitui) e anotar na lista de divergências.
- **Numeração:** a ordem dos arquivos ainda corresponde à ordem dos blocos? Se um bloco foi adicionado/removido/reordenado no HTML, renumerar os `NN-*.md` (com `git mv`) e atualizar o `00-INDICE.md`.
- **Órfãos:** algum bloco do HTML sem arquivo de seção? Criar. Algum arquivo de seção sem bloco no HTML? Marcar como `Status: removido do ar` (não apagar) e mover para uma nota no índice.
- **Pastas:** algo de produção que vazou pra `_refino`/`_versoes` ou vice-versa? Corrigir com `git mv`.

**Fase E — Não tocar produção sem ordem.** Este protocolo **organiza pastas e documenta**; ele **não** aplica texto novo no HTML de produção. Alterar o que está no ar = fluxo de refino → aprovação → `PROTOCOLO-DE-DEPLOY-SITE.md`.

---

## 4. Template do arquivo de seção (`NN-<secao>.md`)

```markdown
# Seção NN — <Nome> · [no ar | em refino | removido do ar]

**Bloco no HTML:** `<id ou âncora>` (ex.: `#inicio`, `<!-- D1 · HERÓI -->`)
**Arquivo(s):** docs/site/index.html  ·  (mobile: docs/site/mobile.html se houver)

## Texto exato (o que aparece)
- **Sobrelinha:** "<texto>"
- **Título:** "<texto>"
- **Subtítulo/corpo:** "<texto>"
- **Botões/CTAs:** "<rótulo>" → <destino>
- **Microtexto:** "<texto>"

## Imagem
- **Arquivo:** assets/img/<arquivo>
- **Descrição breve:** <o que se vê>
- **Papel:** <captura de sistema | atmosfera de usinagem | SVG | vídeo>

## Racional (o porquê — ADR)
- **Por que este texto:** <objeção/gatilho que ataca; ângulo da pesquisa §X>
- **Por que esta imagem:** <o que ela prova ou a emoção que carrega; regra do doc 11 se aplicável>
- **Restrições:** <regras do DS/copy que este bloco precisa respeitar>

## Histórico
- YYYY-MM-DD — <mudança e quem aprovou>
```

---

## 5. Relatório final (entregar ao Mestre)

Curto, em lista:
- **Estrutura:** o que já existia, o que foi criado, o que foi movido (com origem→destino).
- **Espelhos de seção:** quantos arquivos por espelho; quais foram gerados nesta rodada.
- **Divergências encontradas:** onde o doc estava fora de sincronia com o HTML (e se foi corrigido).
- **Pendências:** blocos sem racional preenchido, seções órfãs, etc.
- **Nada em produção foi alterado** (confirmar).

---

## 6. Ordem de execução resumida (checklist)
1. Detectar estado atual (Fase A).
2. Criar `docs/site/LEIA-ME.md` + pastas faltantes.
3. `git mv` refino → `docs/site/_refino/`; versões → `docs/site/_versoes/`; atualizar referências.
4. Criar `docs/marketing/site-no-ar/` e `site-em-refino/` + `00-INDICE.md`.
5. Popular os espelhos de seção (template §4), só onde faltar.
6. Se já existia: verificar sincronia, numeração, órfãos (Fase D) e corrigir com `git mv`.
7. Reportar (§5). Não tocar produção.
