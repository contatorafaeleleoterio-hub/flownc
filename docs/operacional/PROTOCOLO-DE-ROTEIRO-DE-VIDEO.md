# Protocolo — Criação de roteiro para vídeos e animações

**Gatilho:** "criar roteiro de vídeo", "roteiro de animação", "roteiro para a demo", "roteiro de tutorial".
**Objetivo:** produzir um roteiro de gravação/animação **fiel ao produto real** e pronto para quem for gravar/animar, sem invenção. Serve para vídeos de captura de tela (app real) e para animações/motion (explicativas, avisos, hero).
**Regra-mãe:** o roteiro descreve só o que **existe de verdade**. Em captura de app, a fonte que vence é o **contrato visual** (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) + o **guia de interações** (`09-GUIA-INTERACOES.md`). Divergência do que aparece na tela = defeito no roteiro, não licença criativa.

---

## Fase 0 — Perguntas (obrigatória, antes de escrever qualquer roteiro)
Nunca começar o roteiro sem fechar estas respostas. Fazer as perguntas ao Mestre com **opção recomendada já sugerida** (decisão técnica pode vir decidida; decisão de negócio/narrativa se pergunta). Se uma resposta já veio no pedido, não repergunta — confirma em 1 linha.

**Bloco A — Propósito e uso**
1. **Onde vai ser usado?** (página de vendas / anúncio / YouTube / Reels-Shorts / tutorial no app / redes). Pode ser mais de um.
2. **Objetivo único do vídeo** em 1 frase (o que a pessoa deve entender ou fazer depois de ver).
3. **Público:** quem assiste (ex.: programador CNC de oficina que nunca usou o app).
4. **Duração-alvo** e se roda em **autoplay mudo** (define se precisa de legenda e corte seco).

**Bloco B — Tipo e fonte**
5. **Tipo:** captura de tela do **app real**, animação/motion, ou misto.
6. Se captura: **qual build/tela** é a fonte (app real `FlowNC.exe` + contrato — nunca cópia de demonstração, salvo ordem explícita).
7. Se animação: qual **contrato/DS** rege cores, tipografia e componentes (`03/04-DESIGN-SYSTEM`), para a animação não inventar visual.

**Bloco C — Conteúdo (o roteiro em si)**
8. **Cenário concreto:** dados reais de exemplo (nº de arquivos, nomes, pasta, códigos) — usar a nomenclatura **exata do contrato**.
9. **Quais ações/passos** demonstrar e em que ordem (a "história").
10. **Estados especiais a mostrar** (avisos, erros, bloqueios, estado vazio, sucesso) e **de onde nascem** naturalmente no fluxo real.
11. **O que NÃO mostrar** (funções "em breve"/desabilitadas, telas fora do escopo, atalhos que confundem).

**Bloco D — Entrega**
12. **Idioma e tom** (PT-BR direto/tutorial vs. institucional).
13. **Legendas/narração:** com texto na tela? com locução? mudo?
14. **Formato técnico:** proporção (16:9 / 9:16), resolução, tema (claro/escuro), versões a exportar (ex.: com moldura p/ marketing · sem moldura em loop p/ site).
15. **Onde salvar** o roteiro e se **renomeia** algum arquivo.

> Se o vídeo tem duas finalidades (site + marketing), decidir o **miolo único** e as **molduras** (intro/fecho) que mudam entre as versões — não fazer dois roteiros.

---

## Fase 1 — Ler as fontes (só o necessário)
- **Captura de app:** ler `01-PAINEL-CONTRATO-VISUAL.html` (comportamento real: textos literais de botões, ids, chips, contadores, modais) + `09-GUIA-INTERACOES.md` (regras, vocabulário, atalhos) + `02-CONTEXTO-FLOWNC.md` (se o cenário faz sentido pro público). Conferir **cada passo** contra o HTML — nomes de botão, ordem de abas, estados. Onde o guia e o contrato divergem, **o contrato vence**.
- **Animação:** ler o DS (`03/04`) + o material de marca; a mensagem sai do contrato de copy (`docs/marketing/01-COPY-PAGINA.md`), não inventada.
- Não varrer o projeto. Abrir só os docs acima.

## Fase 2 — Escrever o roteiro
Estrutura padrão do arquivo:
1. **Cabeçalho** — título sem número desnecessário; linha "Fonte:" com os docs seguidos; 1 linha de uso.
2. **Objetivo e contexto** — formato, tom, duração-alvo, o que precisa ficar claro (lista curta).
3. **Cenário** — dados concretos (arquivos, pasta, códigos), com a nomenclatura do contrato.
4. **Passo a passo** — cada passo = **1 ação/clique + o que aparece na tela** (marcar com "→" o que o narrador/legenda diz). Citar textos literais e ids/classes do contrato quando ajudar quem grava (`#btn-add`, `.aviso.warn`, etc.).
5. **Observações para a gravação/animação** — transições, hierarquia de cores (DS), pausas nos momentos-chave, ritmo/duração estimada, o que não prometer.

Regras de escrita:
- Vocabulário **do guia** (ex.: "alteração/edição planejada", "Executar", "pasta lembrada").
- Cor nunca é o único sinal (P3): descrever ícone + texto, não só a cor.
- Marcar pausas onde o espectador precisa ler (avisos, bloqueios).
- Não incluir passos de UI que não existem no contrato (conferir antes de escrever).

## Fase 3 — Validação de fidelidade
Antes de entregar, reler o roteiro contra o contrato e marcar no cabeçalho que foi auditado. Checklist:
- [ ] Todo botão/campo citado existe com o **texto literal** do contrato.
- [ ] A ordem de telas/abas/estados bate com o comportamento real.
- [ ] Estados especiais (aviso/erro/bloqueio) nascem de uma causa real e o efeito descrito (trava ou não trava) confere.
- [ ] Nada de tela/função "em breve" ou fora de escopo.
- [ ] Duração estimada cabe no alvo da Fase 0.

## Fase 4 — Entrega
- Salvar no destino combinado (marketing → `docs/marketing/recurso_visuais/roteiro_videos/`).
- Entregar o **caminho absoluto do Windows em bloco de código** (regra de entrega do Mestre).
- Resumo de 2–3 linhas: o que o roteiro cobre + próximo passo (gravar/animar).
- Se o roteiro vem acompanhado de **briefing** (objetivo/formato/ritmo/specs), mantê-lo em arquivo separado (`00-BRIEFING-VIDEO.md`) na mesma pasta.

---

## Anti-padrões (não fazer)
- Escrever o roteiro antes de responder a Fase 0.
- Descrever a UI "de cabeça" ou por mockup antigo em vez do contrato atual.
- Usar cópia de demonstração como fonte quando o alvo é o app real.
- Inventar contadores/números: em captura, os números reais saem da varredura do app (P1).
- Misturar duas finalidades num roteiro confuso em vez de um miolo único + molduras.
