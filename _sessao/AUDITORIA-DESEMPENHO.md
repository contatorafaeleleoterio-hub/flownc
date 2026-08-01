# Auditoria de desempenho — números reais (etapa 1.1)

> Fecha a Fase 2 de `AUDITORIA-DESEMPENHO-PASTA-GRANDE.md` (Missões 1 e 2, escritas por leitura em
> 31/07/2026). Este documento substitui os `[medir]` por números reais, medidos em
> `_sessao/bench/antes-completo.json` (`tools/bench_pasta_grande.py --n 2000 --startup`,
> 01/08/2026). Nenhum arquivo de produção foi tocado nesta etapa — só `tools/bench_pasta_grande.py`
> e `_sessao/`.

---

## A) Veredito em 5 linhas

1. `publish()` é o gargalo real de maior volume, não `createEdit`: **44,3 s / 29,2 s CPU** para
   gravar 2.000 arquivos — e escala **pior que linear** (200→2000 deveria dar ~10×, deu ~16×).
2. A distinção "cache frio vs. aquecido" do plano está confirmada, mas é o cache do **Windows**
   (não o `_text_cache` do app) quem manda: qualquer bridge nova lê rápido se o SO já tiver os
   bytes em memória — o número de `createEdit` depende de **quem lê o corpus primeiro no processo**,
   não da instância da bridge.
3. `_aplicar_swap` O(k×n) é real e caro: com 50 ocorrências/arquivo (corpus "grande"), o mesmo
   `createEdit` sai **3,4× mais CPU** que com 1 ocorrência — confirma o achado #4 da Missão 2.
4. O(N×E) por chamada de `createEdit` está confirmado, mas **não é o item mais urgente**: mesmo em
   E=10 sobre 2.000 arquivos pequenos, o custo (1,3 s) fica bem dentro da meta "≤5 s" da etapa 6b —
   só o corpus "grande" (arquivos reais, ~90 KB) ameaça essa meta (chega a 7,4 s em E=10).
5. **O baseline de `criar edicao em 2000` (37,5 s, 31/07) não bate mais** com o que a máquina mede
   hoje — 3 medições da mesma leitura verdadeiramente fria deram 15.328 ms, 15.230 ms e 10.216 ms:
   sempre bem abaixo dos 37,5 s originais, mas **variando ~34% entre si**. Fora da faixa ±20% que o
   próprio plano previu como "baseline não serve mais de comparação", e com variância própria alta
   demais pra tratar como número fixo. Reportado ao Mestre; ver nota no final deste documento.

---

## B) Erros do plano — herdados da Missão 1 (achados por leitura, 31/07/2026)

*(Conteúdo já correto por leitura; reproduzido aqui sem mudança — a Fase 2 não encontrou motivo
para revisar nenhum dos 4 itens abaixo.)*

1. **Etapa 6b — diagnóstico incompleto.** Os 37,5 s originais foram atribuídos 100% a "espera de
   disco serial". Confirmado por leitura: nenhum lock/sinal Qt no caminho, `_aplicar_swap` é O(k×n)
   mas não era o gargalo medido (CPU baixo no corpus antigo), e `_rebuild_derived` reprocessa
   **todas** as edições acumuladas a cada chamada (O(N×E) por chamada, não testado pelo benchmark
   original que só tinha E=1). Números reais desses 3 pontos: seção C, itens 3 e 4.
2. **Etapa 5 — alegação de rede é hipótese herdada, não confirmada.** "SMB não notifica" nunca teve
   teste, log ou ticket citado nos 3 documentos que a repetem. Além disso, o texto da etapa 5 tinha
   inconsistência interna (5 s vs. 30 s nunca reconciliados) — já corrigida no plano atual (5s
   foco / 30s sem foco).
3. **Etapa 3 — lista de remoção incompleta.** Faltavam `openImporter()`, `pickFolderIntoDrawer()`,
   `repickFolder()`, a variável `rememberedFolder` e o branch de auto-abrir a gaveta em `render()` —
   já incorporados na etapa 3 atual do plano, com decisão do Mestre sobre o atalho "pasta lembrada"
   (recriar via `reimportLastFolder()`).
4. **Ordem — faltava baseline das novas frentes antes da etapa 2.** Resolvido por esta própria etapa
   1.1, que roda antes da etapa 2 tocar qualquer arquivo de produção.

---

## C) Oportunidades novas — ranqueadas com números reais

| # | Achado | Evidência | Número medido (`antes-completo.json`) |
|---|---|---|---|
| 5 | **`publish()` — maior custo absoluto do caminho quente.** Por arquivo: read + encode + write temp + flush+fsync + reread + 2×SHA-256. | `web_bridge.py:889-935`, `core/inplace_save.py:44-97` | **200 arquivos: 2.823 ms (1.125 ms CPU, ~5,6 ms CPU/arquivo). 2.000 arquivos: 44.306 ms (29.203 ms CPU, ~14,6 ms CPU/arquivo)** — **~2,6× mais CPU por arquivo** ao escalar 10×, e o tempo de parede escala ~16× (não ~10×). Não é custo fixo por arquivo: algo degrada com volume (fsync/AV/memória sob pressão — não isolado nesta etapa). **Prioridade nº1 revisada: acima de `createEdit`.** |
| 4 | `_aplicar_swap` O(k×n) — quadrático em nº de ocorrências. | `ui/lote_scan.py:108-116` | Corpus normal (1 ocorrência/arquivo): `criar edicao em 200` = 250 ms CPU. Corpus "grande" (51 ocorrências/arquivo, mesmo N=200): **`[grande] criar edicao em 200` = 859 ms CPU (3,4×)**. Confirma o algoritmo O(k×n); magnitude real relevante já em dezenas de ocorrências. |
| 14 | O(N×E) por chamada de `createEdit` — sessão com E edições acumuladas. | `_rebuild_derived:1274` | Corpus normal N=2000: E=2→313 ms CPU, E=5→672 ms, E=10→1.281 ms CPU (~linear em E, cresce ~4,1× de E=2 a E=10, perto da razão 5×). **Dentro da meta "≤5s" mesmo em E=10.** Corpus grande N=200: E=1→3.672 ms, E=2→3.563 ms, E=5→4.875 ms, **E=10→7.375 ms CPU** (tempo de parede: 3.743/3.566/4.945/**7.441 ms**) — aqui a combinação O(N×E) + O(k×n) (edição #1 é a única com 51 ocorrências e é reprocessada em toda chamada) **ultrapassa os 5s da meta 6b.4** a partir de E≈8-10 em arquivos reais. |
| 1 | `codemirror.bundle.js` (384 KB) carregado eager, `document.write` no `<head>`, incondicional. | `01-PAINEL-CONTRATO-VISUAL.html:1197-1205` | Tamanho confirmado: **384,0 KB** (inalterado). Custo de bloqueio real em ms (parse+exec no QWebEngine) **não medido nesta etapa** — exige trace no navegador/QWebEngine, fora do alcance de um bench Python puro. Ainda CONFIRMADO por código, custo em ms fica pendente para a etapa 12.3. |
| 2 | `beta_guard` reescreve `flownc_meta.json` (fsync) a cada boot, mesmo sem mudança. | `beta_guard.py:86-89,157` | `startup: beta_guard.record_run` = **31,3 ms** (isolado, 1 chamada). Baixo em termos absolutos, mas é fsync incondicional todo boot — o ganho de 12.1 é real, só pequeno em ms. |
| 3 | `ensure_machine_store_initialized()` chamado 2× no boot. | `web_bridge.py:77,171` | **1x isolada: 1,1 ms. 2x seguidas: 2,3 ms.** Custo desprezível neste corpus (poucas máquinas cadastradas) — **rebaixado de prioridade**: o achado (2 chamadas) está confirmado, mas o ganho de cortar para 1x é sub-milissegundo, não milissegundos relevantes de boot. Etapa 12.2 vale como higiene, não como ganho de performance perceptível. |
| 10 | Marshaling real do QWebChannel — `JSON.parse` nunca exercitado pela bancada original. | Node disponível (`v24.18.0`) | `JSON.parse` do maior payload (653,2 KB, `criar edicao em 2000`): **5,7 ms**. Pequeno frente aos 44,3s do publish — não é gargalo, mas confirma que o custo de marshaling em si não é o problema; é geração do payload no Python (json.dumps de estruturas grandes) que pode pesar mais — não isolado nesta etapa. |
| — | **Memória (RSS) sob uso crescente — nunca medida antes.** | `rss_mb()` via ctypes (psutil ausente) | antes de qualquer cenário: **47,8 MB**. Depois de 10 edições acumuladas (2000 arquivos): **84,0 MB**. Depois de importar 2000: **84,9 MB**. Depois de publicar 2000: **83,2 MB**. Crescimento de ~36 MB para o pior caso do plano — não preocupante isoladamente, mas confirma que nada libera memória entre operações (nenhuma queda depois de publicar). |
| 6 | Duas caches sobrepostas sem teto (`_text_cache` + `_read_cache`). | `web_bridge.py:186`, `file_handler.py:38` | Não isolado nesta etapa (exige instrumentação dentro do processo real, não só bancada). Mantém status da Missão 1: CONFIRMADO por código, refina a etapa 8. |
| 7, 8, 9, 12, 13 | Fila de bug-report sem teto / 71% dos `@Slot` despejam `_state` / `setMachineCommand` render duplo / `createEdit` 3 passadas / `folder_monitor.iterdir()` sem try/except | (ver `AUDITORIA-DESEMPENHO-PASTA-GRANDE.md`, Missão 2) | Sem medição nova nesta etapa — são fixes de código pequenos (etapas 5, 7, 9), não dependem de bancada para justificar. Mantidos como estavam. |
| 11 | Arquivos `.nc` reais do repo são menores que o corpus sintético original. | Glob + leitura de `_descarte/exemplo_lote/` | Endereçado nesta etapa: `gerar_pasta(linhas_corpo=4000, ocorrencias_extra=50)` gera arquivos de **~90-100 KB com ~51 ocorrências** — usado nos cenários "[grande]" acima. Mais realista que o corpus de 1,3 KB original, embora ainda não seja um arquivo CAM real de centenas de KB. |

### Achado novo, fora da lista original de 14

- **`publish()` escala pior que linear com N** (item 5 acima) — não estava na Missão 2 original como
  "achado quantificado", só como "território não medido, prioridade alta". Agora está quantificado
  e é o maior número de toda a bancada (57,8 s), maior até que o pior caso de `createEdit`
  (15-37 s). **Isto muda a priorização do plano**: a etapa 6b (paralelizar `_scan_lote`/`createEdit`)
  ataca só metade do problema real de volume — `publish()` merece o mesmo tratamento (leitura já é
  paralelizável pelo mesmo padrão; o `fsync`+reread+SHA-256 por arquivo é I/O-bound, mesmo raciocínio
  do `ThreadPoolExecutor` se aplica). **Fora do escopo desta etapa 1.1** (só mede, não decide
  implementação) — mas o número justifica levar ao Mestre se `publish()` deve entrar no escopo da
  etapa 6b ou virar etapa própria.

### HIPÓTESE sem evidência de código (mantida)
- "SMB não notifica" (etapa 5) — sem teste no repo, só citação repetida entre docs de plano.
- Causa exata da superlinearidade de `publish()` com N (AV, fsync, contenção de disco, pressão de
  memória) — não isolada nesta etapa; medir isso exigiria variar N em mais pontos (ex.: 500, 1000,
  1500) e/ou desligar temporariamente o antivírus, fora do escopo de "estender a bancada".

---

## D) Medido e está OK — não mexer

*(Herdado da Missão 1, sem mudança — nenhum item abaixo foi contradito pela Fase 2.)*

- UI Qt legada embarca no `.exe` mas não roda em runtime no caminho real (`FLOWNC_WEB_UI` padrão) —
  irrelevante para performance.
- `core.verifier`/`replacer`/`replacement_plan`/`preset_store`/`batch` — confirmados ausentes do
  `.exe`. Zero custo.
- `ui.components.compositor_v4` — usado no caminho real, não é código morto.
- `_escopos_das_edicoes` — já O(E), já otimizado.
- Nenhum lock/mutex/sinal-Qt-por-arquivo no caminho `createEdit`/`publish`.
- Zero uso de `@lru_cache` em código da aplicação.
- `_quick_access_folders` já tem teto explícito (5 itens).
- Setup do `QWebEngineView`/`QWebChannel` é padrão, sem customização suspeita.
- `history_store` sem teto existe só na UI Qt legada — fora do caminho que o plano mexe.

**Novo item confirmado nesta etapa:** leitura sequencial vs. paralela (8 workers) de 200 arquivos
pequenos deu **56 ms vs. 58 ms** — sem ganho no corpus pequeno (overhead de threads ≈ ganho de
paralelismo em arquivos de 1,3 KB). O ganho do `ThreadPoolExecutor` da etapa 6b só deve aparecer
com arquivos maiores ou I/O mais lento (rede) — não validar a etapa 6b só com o corpus pequeno.

---

## Nota metodológica sobre `criar edicao em 2000` (item 5 do veredito)

O número de "criar edicao em 2000" dentro de `antes-completo.json` (740 ms) **não é comparável** ao
`criar edicao #1 (acumulada, 2000)` do mesmo arquivo (10.216 ms), mesmo sendo o mesmo swap
(G54→G55) sobre o mesmo corpus: a bancada roda `criar edicao #1` **antes**, na mesma execução do
processo, o que aquece o cache de arquivos do Windows para todos os 2.000 arquivos — daí a bridge
nova de "criar edicao em 2000" ler rápido mesmo com `_text_cache` vazio (o cache que importa aqui é
do sistema operacional, não da instância da bridge). Medi o cenário verdadeiramente frio (processo
novo, sem nenhuma leitura anterior) 3 vezes, em execuções separadas: **15.328 ms, 15.230 ms e
10.216 ms** — sempre bem abaixo dos 37.482 ms de 31/07/2026 (divergência de 59% a 73%, fora da
faixa ±20% que o próprio plano previu como limite de confiança), mas com **variação de ~34% entre
si**, maior do que eu esperava para "o mesmo cenário, a mesma máquina, o mesmo dia". Reportado ao
Mestre: a causa mais provável é mudança de condições da máquina entre 31/07 e hoje (AV, estado de
disco, outros processos) somada a variância real de disco/SO run-a-run — não há evidência de que o
código do caminho quente mudou (nenhum commit tocou `web_bridge.py`/`lote_scan.py` desde então,
verificado por `git log`). **Recomendação:** tratar `antes-completo.json` (ordem de 10-15 s para o
cenário verdadeiramente frio, não um número único fixo) como o baseline operante da etapa 6b daqui
em diante, não o `antes.json` de 31/07 — e, ao medir "depois" na etapa 6b, rodar 2-3 vezes e
comparar faixas, não um único número contra outro único número.
