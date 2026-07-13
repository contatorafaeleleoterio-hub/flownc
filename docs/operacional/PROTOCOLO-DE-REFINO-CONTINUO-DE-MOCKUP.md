# PROTOCOLO — Refino Contínuo de Mockup (rodadas incrementais e seguras)

**Origem:** sessão 12–13/07/2026 (auditoria ao vivo do `01-MOCKUP-EXPLORER.html` + Rodada 3). Compila o aprendizado e as decisões num ciclo **repetível**: cada execução = 1 rodada, melhoria incremental, sem regressão e sem mudar a dinâmica aprovada.
**Quando usar:** sempre que o Mestre pedir "rodada de refino do mockup X", "está confuso, melhora", ou após qualquer entrega de rodada num mockup HTML monólito.
**Gatilho sugerido:** `rodar refino do mockup` (+ caminho do arquivo, se houver mais de um).

---

## Regra-mãe (inegociável)

A dinâmica aprovada pelo Mestre **não muda** — o refino só pode: corrigir bug, alinhar com decisões já registradas, aplicar regra de usinagem/comando, reduzir ruído e clarear o próximo passo do operador. Mudança de dinâmica = proposta separada, nunca dentro de uma rodada.

## O ciclo (7 passos por rodada)

### 1. Abrir vivo, nunca só ler
Servir a pasta (`python -m http.server` no diretório do mockup) e abrir no navegador com F12.
- **Portão de entrada:** console sem erro + seed/dados carregados. Página vazia = bug fatal primeiro, rodada depois.
- Percorrer o fluxo COMPLETO como operador (ponta a ponta, clicando), não por trechos de código. Lição: a rodada 2 foi entregue "concluída" com a página 100% morta por 1 variável renomeada.

### 2. Auditar contra as 4 famílias (na ordem)
1. **Bugs que mentem sobre o estado** — botão/título que afirma o que não aconteceu (ex.: Conferir abrindo "Relatório de execução — Concluído"); ação destrutiva sem trava; formulário que não zera após aplicar (clique duplo duplica); números que não batem entre rodapé/cabeçalhos/prévia ("uma verdade por número"); plural quebrado.
2. **Contradições com decisões registradas** — ler ANTES o doc de decisões da frente (ex.: `03-DECISOES-PAINEL.md`) e caçar violações (ex.: chip `G54→G55` vivo após a decisão A1 extingui-lo). Decisão tomada não se repropõe — se cumpre.
3. **Regras de usinagem/comando** — todo campo que edita código precisa da regra espelho: código modal repetido → troca todas as ocorrências com relatório; **valores distintos no mesmo arquivo → aviso de conflito, NUNCA troca cega** (padrão das 5 regras Fanuc do WCS; vale para T/H, S, M); rótulo do campo = efeito real no código (ex.: "Rotação Máxima" mentia sobre substituir S); parâmetro incompleto explicitado (ex.: G68 sem centro → dizer "em torno do zero da peça").
4. **Excesso de informação / usuário perdido** — links repetidos, grupos vazios verbosos, colunas redundantes com gaveta aberta, falta de "qual é o próximo passo".

### 3. Compilar em plano numerado (índice curto)
Formato da regra global: `N. Título — 1 linha — **modelo mínimo**`. Ordem: bug destrutivo → dependências → decisões violadas → regras de usinagem → ruído/orientação → registro. Salvar como `PLANO-EXECUCAO-MOCKUP-RODADA-N.md` **na pasta do experimento**. Máx. 6–9 etapas por rodada (rodada curta > rodada heroica).

### 4. Executar UMA etapa por vez, com gate
Aplicar a etapa, reportar em 2–3 linhas e **esperar "pode seguir"**. Edições cirúrgicas (grep/âncora → Edit), nunca reescrever blocos que funcionam. Achado novo do Mestre no meio da rodada vira **Etapa 0** do plano (registrado + status), não trabalho invisível.

### 5. Validar de dois jeitos (após CADA etapa)
- **Sintaxe:** `node -e "new Function(bloco)"` sobre cada `<script>` do monólito (pega erro de parse sem navegador).
- **Smoke de 30s:** abrir no navegador, F12 limpo, seed vivo, exercitar o trecho tocado. "Sintaxe ok" ≠ "página viva". Se o navegador/MCP cair, declarar o smoke como pendente no report — nunca fingir que validou.

### 6. Registrar (a rodada só existe se estiver escrita)
- Plano da rodada: riscar ~~etapa concluída~~, status por etapa.
- Doc de decisões da frente: regras novas que nasceram na rodada (com o porquê).
- `LESSONS.md`: só lição generalizável (classe de bug, não o bug).
- `NOTAS-DS.md` (ou equivalente): componente novo candidato ao DS — o DS/contrato canônico **não muda** antes da homologação.

### 7. Fechar a rodada
Resumo: o que melhorou, o que ficou pendente, qual a próxima etapa/rodada. A próxima execução deste protocolo recomeça no passo 1 — **o passo 2 sempre roda de novo inteiro** (melhoria contínua: cada rodada re-audita, porque etapa anterior pode ter criado problema novo).

---

## Checklist de qualidade acumulado (aplicar em toda rodada)

| # | Regra | Origem |
|---|---|---|
| 1 | Modal/relatório usado por 2 momentos do fluxo → modo explícito (título + tempo verbal futuro×passado + ações próprias) + trava nas ações destrutivas | Conferir≠Executar |
| 2 | Slot lateral é ÚNICO: gavetas se alternam (uma por vez), nunca empilham; exceções (ex.: Editor 2D) documentadas | Etapa 0 R3 |
| 3 | Uma lista, uma verdade: painel não duplica lista visível — a lista principal é o navegador (ativo destacado + dirty-dot) | Etapa 0 R3 |
| 4 | Gaveta aberta → lista compacta (só o essencial) em QUALQUER largura; colunas voltam ao fechar | B7 ampliada |
| 5 | Aplicar/Executar → formulário zera, prévia some, CTA desarma (repetir clique não pode duplicar) | Etapa 3 R3 |
| 6 | Todos os contadores saem da MESMA função de contagem | uma verdade por número |
| 7 | Plural sempre por ternário completo (`n===1?'edição':'edições'`), nunca sufixo concatenado nem "(ões)" em CTA | ediçãoões |
| 8 | Código modal com valores distintos no arquivo → aviso, nunca troca cega (WCS, T/H, S…) | 5 regras Fanuc |
| 9 | Rótulo humanizado acompanha o código (M8 · Fluido), e nome do campo = efeito real | Setup humanizado |
| 10 | Esc fecha modais e popovers não-destrutivos | Etapa 3 R3 |
| 11 | Estado vazio ocupa 1 linha; affordance repetida (ex.: Replicar) só aparece quando útil | Etapa 6 R3 |

## Papéis fixos dos arquivos

- **Mockup monólito** (`01-*.html` do experimento) — único alvo de edição da rodada.
- **`0X-DECISOES-*.md`** — fonte de verdade das regras; ler antes, atualizar depois.
- **`PLANO-EXECUCAO-MOCKUP-RODADA-N.md`** — acompanhamento vivo da rodada (1 arquivo por rodada).
- **Contrato canônico + DS** — intocáveis até homologação do Mestre.

## Critério de parada da frente

Rodadas continuam enquanto o passo 2 encontrar item das famílias 1–3 (bug, contradição, regra de usinagem). Quando uma rodada só encontrar família 4 (polimento), reportar ao Mestre que o mockup está pronto para **homologação** (aí entram Protocolo de Revisão Visual + port ao app).
