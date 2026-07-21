# Graphify — grafo de conhecimento do FlowNC

Pasta canônica do **graphify** (grafo de conhecimento do código). O grafo lê o
código do app com tree-sitter, 100% local, sem LLM e sem custo. Serve para
consultar a arquitetura sem varrer arquivo por arquivo.

**Escopo do grafo:** só o app (`flownc/`, código + testes). Biblioteca de
terceiros (`codemirror.bundle.js`), site/marketing, scripts de `_sessao/` e
ferramentas ficam **de fora** — regras em `.graphifyignore` na raiz. Os contratos
de `docs/_canonico/` e `docs/marketing/` **não** entram no grafo (são lidos direto).

## O que tem aqui

| Item | O que é |
|---|---|
| `PAINEL-PADRAO.html` | **Painel de diagnóstico canônico.** Sempre reflete o estado atual do código: saúde, limpeza/fora-do-lugar, pontos de atenção (onde pisar com cuidado) e áreas do sistema. É regenerado — não editar à mão. |
| `fotos-do-mapa/` | **Acervo de fotos datadas.** Cada arquivo `AAAA-MM-DD-diagnostico.html` é o painel congelado naquela data. Documento de conferência e acompanhamento — dá pra comparar a evolução do código no tempo. |

## Como atualizar (depois de mexer no código do app)

Três comandos, da raiz do projeto:

```
graphify . --code-only
graphify cluster-only .
python tools/graphify_painel.py
```

Isso reconstrói o grafo (local, sem custo) e regrava o `PAINEL-PADRAO.html`.

## Como tirar uma foto (marco / antes de uma grande mudança / conferência)

Mesma coisa, com `--foto` no fim:

```
python tools/graphify_painel.py --foto
```

Salva o painel atual também em `fotos-do-mapa/AAAA-MM-DD-diagnostico.html`.

## Como ler o painel

1. **Saúde geral** — semáforo. Dependências circulares em 0 = bom.
2. **Limpeza / fora do lugar** — arquivos numa pasta que não combina com o que
   são. Marque, copie a aprovação e cole no chat que o agente aplica.
   *O grafo não detecta "código morto" com segurança* (perde imports do tipo
   `modulo.funcao()`) — por isso essa categoria foi deixada de fora de propósito.
3. **Pontos de atenção** — arquivos centrais: quanto mais gente depende deles,
   mais uma mudança ali se espalha. Não é defeito, é mapa de risco.
4. **Arquivos soltos** — sem ligação com o resto.
5. **Áreas do sistema** — tamanho de cada parte (Núcleo, UI, Testes...).

## Gerador

`tools/graphify_painel.py` — lê `graphify-out/graph.json` e escreve o painel aqui.
O `graphify-out/` é regenerável e fica fora do git; **esta pasta canônica é a
fonte versionada** do painel e das fotos.
