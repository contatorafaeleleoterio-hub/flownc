# 19 — Pipeline de auto-melhoria em loop (uma melhoria por rodada)

**Para:** agente do **Antigravity** (ou equivalente com acesso ao repo). **Modo:** autônomo por rodada.
**Ideia:** cada vez que o Mestre roda o comando, o agente encontra **UMA** melhoria de design de alto
valor, aplica, verifica, registra e sobe num **preview** (não na produção). O Mestre olha e aprova a
promoção. Rodando de novo, o sistema **converge** — melhora sem repetir nem regredir.

**Alvo padrão:** a página de vendas em `site/v3/` (build da Versão 4 Storytelling).
**Regra de deploy (decisão do Mestre):** **preview + aprovação manual.** O agente NUNCA promove pra
produção sozinho.

---

## 0. Os 3 trilhos que impedem o loop de piorar o site

1. **Rubrica fixa (o alvo)** — §2. O agente mede contra ela, não contra o gosto dele.
2. **Ledger persistente** — `site/v3/MELHORIAS-LEDGER.md`. Toda rodada lê antes e escreve depois:
   assim **não repete** e **não desfaz** o que já melhorou.
3. **Verificação obrigatória antes do preview** — §4. Nada sobe sem passar.

Se faltar qualquer trilho, PARE e avise — não improvise mudança sem alvo.

---

## 1. Estado persistente (crie na 1ª rodada se não existir)

- **Ledger:** `site/v3/MELHORIAS-LEDGER.md` — tabela: `# · data · melhoria · arquivos · resultado · commit`.
  Na 1ª execução, se não existir, crie com o cabeçalho e uma linha "baseline".

---

## 2. Rubrica de design (o alvo — ordem = prioridade)

O agente audita a página contra estas dimensões e só considera melhorias que ataquem uma delas:

1. **Defeito de fidelidade** ao contrato/Design System `docs/marketing/02-DS-PAGINA.md`: tokens fora do
   `:root`, cor fora de papel (laranja só em CTA), tipografia > 2 famílias, alternância de seções errada.
2. **Antipadrão do DS §5 presente:** countdown falso, selo dourado, emoji em elemento estrutural,
   imagem de IA como prova de produto, gradiente pesado no texto. (Remoção = alta prioridade.)
3. **Acessibilidade:** contraste < 4.5:1, falta de `aria`/`label`/`alt`, foco invisível, ordem de leitura.
4. **Performance:** imagem-líder sem WebP @2x/@1x, sem `width`/`height` (CLS), LCP pesado, JS bloqueante.
5. **Fidelidade ao storytelling:** arco D1→D7 intacto, usinagem protagonista, **máx. 2 telas de sistema**,
   hero sem tela de sistema (regra do `11`).
6. **Copy fiel ao contrato** `14-COPY`/`01-COPY` — nunca inventar/parafrasear texto aprovado.
7. **Responsividade** desktop **e** mobile (regra do projeto).
8. **Polimento fino** (espaçamento, hierarquia, microinteração) — só depois que 1–7 estiverem limpas.

**Regra anti-degradação:** melhoria = corrigir um item da rubrica. **Proibido** "redesenhar por gosto",
adicionar decoração, ou trocar algo que já está conforme. Na dúvida entre duas, escolha a de **maior
impacto e menor risco**.

---

## 3. O pipeline de UMA rodada (execute em sequência, sem parar pra perguntar)

**Fase 1 — Auditar.** Leia o ledger (§1) e a rubrica (§2). Percorra `site/v3/index.html` + CSS + JS.
Liste os candidatos a melhoria que **ainda não estão no ledger**. Ranqueie por (impacto ÷ risco).

**Fase 2 — Escolher 1.** Pegue o topo do ranking. **Se nenhum candidato valer a pena** (página já
conforme nas dimensões 1–7), NÃO invente: escreva no relatório "convergiu — sem melhoria de alto valor
nesta rodada" e encerre.

**Fase 3 — Aplicar (atômica).** Faça **só** essa mudança. Se ela tocar o contrato visual/DS, ajuste a
fonte primeiro (regra "mockup/contrato primeiro"), depois o `site/v3`. Nada de mudanças extras "de brinde".

**Fase 4 — Verificar (obrigatório antes de subir).**
- Abra a página e **compare antes/depois** — a mudança melhorou o item e **não regrediu** nenhum item já
  registrado no ledger?
- Referências (CSS/JS/img) não quebraram? Contraste do que foi tocado ≥ 4.5:1?
- Se tocou código do app (`flownc/`): rode `ruff`, `mypy`, `pytest` — todos verdes.
- O formulário de leads continua íntegro (não quebrou o `form.js`/endpoint)?
- Se algo falhar, **reverta a mudança** e registre a tentativa como "revertida" no ledger. Não suba defeito.

**Fase 5 — Registrar.** Acrescente uma linha ao `MELHORIAS-LEDGER.md` (o quê, por quê, arquivos, resultado).
Faça um commit atômico numa branch de preview: `git checkout -B preview-melhorias && git add -A &&
git commit -m "melhoria: <resumo>"`. **Não** commite em `master`.

**Fase 6 — Preview (não produção).** Suba a branch `preview-melhorias` (`git push -u origin
preview-melhorias`). O Cloudflare Pages gera uma **URL de preview** automática dessa branch. Pegue essa
URL. **NÃO** promova pra produção, **NÃO** mexa em `master`.

---

## 4. Relatório final da rodada (entrega ao Mestre)

Curto:
- **Melhoria aplicada:** o quê e por quê (qual item da rubrica atacou).
- **Antes → depois:** 1 frase de cada.
- **Verificação:** o que passou (testes/visual/contraste).
- **Preview:** a URL pra o Mestre olhar.
- **Próximo candidato:** o 2º do ranking, pra dar visibilidade do que vem na próxima rodada.
- Encerrar com: *"Rode de novo quando quiser a próxima melhoria; aprove o preview pra promover."*

---

## 5. Como o Mestre promove pra produção (fora do loop, 1 clique)

Quando gostar do preview, o Mestre pede: *"promova a preview-melhorias"* → aí sim faz o merge em
`master` e o deploy sai da raiz `site/` (regra do deploy: Functions/D1 só saem da raiz na master).
Enquanto não aprovar, produção fica intocada.

---

## 6. Comando único para o Mestre iniciar cada rodada (cole no Antigravity)

```
Leia docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/19-PIPELINE-AUTOMELHORIA.md e execute UMA rodada
completa de forma autônoma, sem parar pra me perguntar.

Alvo: site/v3/. Faça exatamente as Fases 1 a 6: audite contra a rubrica, escolha a melhoria de maior
impacto e menor risco que ainda não esteja no MELHORIAS-LEDGER.md, aplique só ela, verifique (sem
regressão; testes verdes se tocar o app; form de leads íntegro), registre no ledger, commite na branch
preview-melhorias e suba pra gerar a URL de preview. NÃO toque em master nem publique em produção. Se a
página já estiver conforme e não houver melhoria de alto valor, diga que convergiu e pare.

No fim me entregue só o relatório da seção 4, com a URL de preview.
```

## 7. Modelo recomendado
Use **Gemini 3 Pro** (ou Claude Opus/Sonnet Thinking) — a fase de auditoria e de "não regredir" exige
raciocínio. Flash tende a inventar mudança de gosto e a não perceber regressão.

---

## 8. Por que isso converge (e não vira loop infinito de retrabalho)
- O **ledger** impede repetir e desfazer → cada rodada parte de um estado melhor.
- A **rubrica ordenada** faz atacar primeiro o que importa; quando 1–7 estão limpas, ele **declara
  convergência** em vez de forçar mudança.
- O **preview + aprovação** te mantém como juiz final: nada degrada produção sem seu aval.
