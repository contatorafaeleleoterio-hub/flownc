# PROTOCOLO DE LIMPEZA / ARQUIVAMENTO — FlowNC

> **Quando ler/usar este documento:** SÓ quando o Mestre pedir *limpar o projeto /
> limpeza de arquivos / arquivar documentos antigos / organizar a documentação*.
> Fora disso, **não abrir** (economia de contexto).

Objetivo: tirar do caminho os documentos que já cumpriram seu papel (planos
executados, pesquisas/relatórios pontuais, propostas superadas) para que **não virem
contexto-lixo** que ocupa espaço e confunde os próximos agentes — **sem perder nada**:
tudo é **movido para arquivo** (nunca apagado), preservando o histórico do git.

---

## 1. Regras de ouro (inegociáveis)
1. **Arquivar ≠ apagar.** Documento nunca é deletado: é **movido** para a pasta de
   arquivo. (Base: arquivamento preserva histórico e tira o item da vista padrão.)
   **Única exceção:** duplicata exata verificada por hash — ver §1.1.
2. **Preservar histórico:** mover sempre com **`git mv`** (mantém o log/blame do arquivo).
3. **Propor antes de mover (dry-run + aprovação).** O agente primeiro **lista os
   candidatos com o motivo de cada um** e espera o "pode arquivar" do Mestre. Só então move.
4. **Manifesto de cada limpeza:** registrar o que foi movido, quando e por quê — para ser
   **100% reversível**.
5. **Lista de protegidos é sagrada:** nunca arquivar o que está na seção 4.
6. **Em dúvida, NÃO arquiva.** Item ambíguo fica onde está e entra como pergunta ao Mestre.

---

## 1.1 Exceção única — duplicata exata se apaga, não se arquiva

> Estabelecida em **04/08/2026**, a partir de um caso real: `docs/planos/PLANO-HIERARQUIA-PROPOSITO-E-SECAO-OPERADOR - Copia.md`, cópia byte a byte do original, solta e não rastreada pelo git.

### O raciocínio

A regra "arquivar ≠ apagar" existe para **não perder informação**. Ela pressupõe que o
arquivo carrega algo que só existe ali.

Uma **duplicata exata não carrega nada**. Cada byte dela já está em outro arquivo, commitado.
Mandá-la para `_arquivo/` não preserva informação nenhuma — **cria uma terceira cópia do
mesmo texto**, dentro da pasta cuja função é justamente reduzir contexto-lixo. Aplicar a
regra ao pé da letra aqui produz o oposto do que a regra quer.

**Portanto:** duplicata exata **se apaga**. Não é exceção à regra — é a regra sendo aplicada
ao seu propósito, em vez de à sua letra.

### As 3 condições (todas obrigatórias, verificadas ANTES de apagar)

1. **Hash idêntico.** `sha256sum` dos dois arquivos retorna o mesmo valor. Não vale
   "parece igual", não vale `diff` sem conferir hash, não vale tamanho igual.
2. **O sobrevivente está commitado.** `git log --oneline -1 -- <original>` retorna um commit.
   Se o original também for `??` (não rastreado), **não apagar** — nesse caso arquive um dos
   dois pelo procedimento normal, porque não há rede de segurança.
3. **A duplicata é a não rastreada.** Apaga-se sempre a cópia `??`, nunca a versão que tem
   histórico. Se ambas estiverem commitadas, use `git rm` na cópia (o histórico dela fica no git).

### Procedimento

```bash
# 1. provar que são idênticas
sha256sum "<original>" "<copia>"

# 2. provar que o original tem rede de segurança
git log --oneline -1 -- "<original>"
git status --porcelain "<pasta>"

# 3. só então apagar a cópia (não rastreada = Remove-Item / rm)

# 4. confirmar que o original sobreviveu intacto
sha256sum "<original>"
```

Mostrar os hashes ao Mestre **antes** de apagar. Registrar na seção 8 (histórico), mesmo sem
manifesto — apagar não gera pasta de data.

### O que NÃO se enquadra (arquivar normalmente)

- **Quase-duplicata.** Um caractere de diferença já é conteúdo único. Hash diferente = arquiva.
- **Duplicata semântica.** Dois documentos que *dizem a mesma coisa* com palavras diferentes
  (§3, "duplica verdade que já mora num canônico"). Isso é redundância de conteúdo, não cópia
  de arquivo — e a redação pode ter valor. **Arquiva.**
- **Versão anterior do mesmo doc.** Não é duplicata, é histórico. Arquiva.
- **Cópia deliberada de trabalho** (ex.: `cp` do contrato visual antes de editar, exigido pelo
  ciclo cópia→aprovação→oficial). Enquanto o ciclo estiver aberto, **não é lixo** — é a rede
  de segurança. Só entra em limpeza depois de o ciclo fechar.

---

## 2. Destino do arquivo
- **`_arquivo/AAAA-MM-DD/`** — pasta de arquivamento desta rotina (retrievable: serve de
  consulta histórica se precisar). Cada limpeza cria a subpasta da data.
- **`_arquivo/AAAA-MM-DD/MANIFESTO.md`** — tabela do que foi movido: `caminho original →
  novo caminho · motivo · data`.
- **`_descarte/` é coisa diferente** (não usar aqui): é o cemitério de material da
  **versão antiga/obsoleto**, que "não se consulta nem implementa". O arquivamento de
  rotina (docs concluídos, mas com valor histórico) vai para `_arquivo/`, não para `_descarte/`.

---

## 3. O que PODE ser arquivado (candidatos típicos)
- **Planos de execução já concluídos** (ex.: `PLAN.md` antigo que virou trabalho feito;
  propostas OpenSpec já aplicadas/arquivadas que sobraram soltas).
- **Documentos de pesquisa / relatórios / auditorias pontuais** cujo trabalho **já foi
  executado** ou **consolidado** na fonte de verdade (ex.: laudos, correções aplicadas,
  relatórios de QA de rodadas passadas, análises one-off).
- **Propostas / mockups / specs superados** por uma versão aprovada mais nova (o vencedor
  vira contrato; o anterior é arquivado — alinhado à regra "material anterior em `_descarte/`"
  quando for de versão antiga; senão, `_arquivo/`).
- **Documentos duplicados** que só repetem o que já está num canônico/vivo — isto é
  **duplicata semântica** (diz a mesma coisa com outras palavras) e vai para `_arquivo/`.
  Não confundir com **duplicata exata** (mesmo hash), que se apaga — ver §1.1.
- **Saídas geradas** commitadas por engano (artefatos de teste, dumps, screenshots de
  rodada, JSONs de resultado) — preferir **`.gitignore`** a arquivar.

### Heurística de "está obsoleto?"
Marque como candidato se **qualquer** for verdade e **nenhum** protegido (seção 4):
- O trabalho descrito **já foi feito/mergeado** e o doc não é referência viva.
- Foi **substituído** por um documento canônico/aprovado mais novo.
- Está **marcado como concluído/arquivado** no próprio texto ou no HANDOFF/CONTEXTO.
- **Duplica** verdade que já mora num canônico — sem informação única a preservar.
  *(Se a duplicação for byte a byte, não é caso de arquivamento: ver §1.1.)*
- **Não é citado** por nenhum guia (CLAUDE.md, 02-CONTEXTO §18, 00-LEIA-ME, README).

---

## 4. NUNCA arquivar (lista de protegidos)
- **Contratos canônicos:** tudo em `docs/_canonico/` (01…11) e `docs/logo/`.
- **Guias / fonte de verdade vivos:** `CLAUDE.md`, `docs/_canonico/02-CONTEXTO-FLOWNC.md`,
  `HANDOFF.md`, `PLAN.md` **atual**, `CONTRIBUTING.md`, `LESSONS.md`, `MEMORY.md`,
  `docs/README.md`, e os protocolos `docs/operacional/PROTOCOLO-DE-TESTES.md` e
  `PROTOCOLO-DE-LIMPEZA.md` (este).
- **Código e configs:** `flownc/` (exceto saídas geradas), `openspec/` com mudanças
  **ativas**, specs em uso, `*.spec`, `pyproject.toml`, `.gitignore`.
- **Histórico/versionamento:** `docs/operacional/HISTORICO-VERSOES.md`, `.git/`.

---

## 5. Procedimento passo a passo
1. **Varredura dirigida** (não varrer tudo à toa): listar `*.md`/`*.html` em `docs/`
   (fora de `_canonico/` e `_arquivo/`), na raiz, e propostas OpenSpec já arquivadas
   soltas. Conferir cada um contra a seção 4 (protegidos) e a heurística da seção 3.
2. **Montar a proposta:** tabela `arquivo · motivo · ação sugerida (arquivar / gitignore /
   manter)`. Apresentar ao Mestre em **lista simples, sem jargão**.
3. **Aguardar aprovação** ("pode arquivar"). Sem aprovação, nada se move.
4. **Mover** os aprovados com `git mv <orig> _arquivo/AAAA-MM-DD/<orig>` (preserva histórico).
5. **Escrever o `MANIFESTO.md`** da data com origem → destino → motivo.
6. **Religar referências:** se algum guia citava um doc movido, atualizar o link (ou
   remover a citação). Garantir que nenhum índice aponte para o vazio.
7. **Saídas geradas:** em vez de arquivar, adicionar ao `.gitignore` (ex.: `screenshots/`,
   `flownc/tests/_qa_findings.json`).
8. **Commit** (sem push, salvo pedido): `chore(docs): arquivar documentos concluídos (AAAA-MM-DD)`.
9. **Resumo ao Mestre:** 2–3 linhas do que saiu da vista e onde ficou guardado.

---

## 6. Prevenção (evitar gerar lixo na origem)
- **Atualizar > criar.** Preferir consolidar na fonte de verdade (`02-CONTEXTO`,
  `PLAN.md`, `HANDOFF.md`) a criar um doc novo. Doc novo só quando há um artefato com
  vida própria (ex.: um protocolo, um contrato).
- **Trabalho temporário** (rascunhos, sondas, scripts de uma vez) vai para o **scratchpad
  da sessão**, fora do repositório — não para `docs/`.
- **Todo doc one-off** (pesquisa/relatório/auditoria) nasce com um **status no topo**
  (`EM ANDAMENTO` / `CONCLUÍDO em AAAA-MM-DD`) para o próximo agente saber se já pode arquivar.
- **Artefatos regenerados** (screenshots, JSONs de resultado, builds) ficam no `.gitignore`.

---

## 7. Restaurar um arquivo (reversibilidade)
Achar a linha no `MANIFESTO.md` da data e desfazer com `git mv` de volta ao caminho
original. Como o histórico foi preservado, `git log --follow` mostra a vida inteira do arquivo.

---

## 8. Histórico de limpezas
- **2026-08-04** — 1 item **apagado** (não arquivado), pela exceção da §1.1 criada nesta data:
  `docs/planos/PLANO-HIERARQUIA-PROPOSITO-E-SECAO-OPERADOR - Copia.md`, cópia byte a byte do
  original (SHA-256 `6c07f0ec…` nos dois), não rastreada pelo git; original commitado em
  `afd12f9` e intacto após a remoção. Sem manifesto — apagar não gera pasta de data.
- **2026-07-02** — 4 itens arquivados (protocolo de build duplicado; pasta `REFATORACAO-2026-06-29/` concluída — auditoria pendente em `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md`; 2 planos executados da raiz). `PROTOCOLO-REVISAO-VISUAL` refinado e movido para `docs/operacional/`. Manifesto: `_arquivo/2026-07-02/MANIFESTO.md`.
- **2026-06-27** — 3 arquivos arquivados (missão Lote por port manual, superada pela UI-HTML): `MISAO-SISTEMA-FIEL-AO-CONTRATO.md` + `PROTOCOLO-EXECUCAO-MISSAO-LOTE.md` + `Protocolos/README.md`. Manifesto: `_arquivo/2026-06-27/MANIFESTO.md`.

---

*Base de boas práticas:* GitHub Docs (arquivamento de conteúdo) + Git (`git mv` preserva
histórico). Princípios aplicados: arquivar≠apagar, reversibilidade, manifesto de integridade.
