# ITEM 09 — Menu do usuário (estado neutro)

**Status:** pendente (plano revisado e completo) · **Tipo:** UI · **Prioridade:** 9 (independente, rápido) · **Depende de:** —
**Revisado em 2026-06-30** após auditoria de código (contrato `01`: bloco do usuário `sbnav__foot` 1098-1104; linha de direitos `sbnav__legal` 1105 e `about-legal` 1529; CSS `sbnav__avatar/finfo/fname/frole` 210-217).

## Objetivo
Remover o usuário fixo **"Rafael / Operador CNC"** do rodapé do menu lateral e exibir um **estado neutro de não autenticado**, preparando para login futuro do operador. **Não tocar na linha de direitos autorais** (essa é a marca/titular, não o usuário logado).

## Meta (critério de conclusão)
O `sbnav__foot` (1098-1104) não exibe "Rafael" nem "Operador CNC": mostra avatar genérico + rótulo neutro coerente com o DS. A linha `© 2026 Rafael Eleotério · Todos os direitos reservados` (1105) e a do "Sobre" (1529) **permanecem intactas** (titular dos direitos ≠ usuário). Fidelidade conferida contra DS `03`. Mudança só de marcação/estilo; sem regressão.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Rótulo neutro = "Convidado" (passivo), NÃO "Entrar".** Como não há login implementado, um botão "Entrar" seria afordância falsa (clica e nada acontece). Estado deslogado passivo: avatar genérico + "Convidado" (sem o sub-rótulo "Operador CNC", ou trocado por algo neutro como "Não conectado"). Quando o login existir, vira "Entrar"/conta. Decidido por boa prática — não precisa perguntar.
- **Não mexer nos direitos autorais (1105, 1529).** "Rafael Eleotério" ali é o **titular** (marca/copyright), consolidado em sessão anterior — fora do escopo deste item, que trata só do *usuário logado*. Confundir os dois apagaria o copyright legítimo.
- **Avatar genérico, sem iniciais.** Trocar "RF" por ícone de usuário neutro (silhueta), não iniciais de pessoa real.

## Causa raiz (validada no código)
- ✔ Usuário fixo está em 3 nós do `sbnav__foot`: avatar "RF" (1099), `sbnav__fname` "Rafael" (1101), `sbnav__frole` "Operador CNC" (1102) → editar só estes.
- ✔ Direitos são bloco separado: `sbnav__legal` (1105) e `about-legal` (1529) carregam o copyright do titular — **não** são o usuário; não tocar.
- ✔ CSS já comporta o estado: `sbnav__avatar` (212) tem fundo `--brand-blue` e centraliza conteúdo → aceita um SVG de silhueta sem novo layout; `sbnav__frole` (216) é opcional.

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **DS:** definir o **estado de usuário deslogado** (avatar silhueta + rótulo "Convidado", sub-rótulo neutro opcional). *Verifica:* componente no DS, sem cor/variante nova.
Passo 2 — **Contrato `01`:** no `sbnav__foot` (1098-1104), trocar "RF"→SVG de silhueta, "Rafael"→"Convidado", e remover/neutralizar "Operador CNC". **Não** alterar 1105 nem 1529. *Verifica:* menu mostra estado neutro; copyright permanece; modo recolhido (`nav-col`) ainda centra o avatar (217).
Passo 3 — **Fidelidade:** conferir item a item contra o DS nos dois modos do menu (expandido e `nav-col`). *Verifica:* sem divergência visual.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não distinguia usuário (a trocar) de direitos autorais (a manter) → resolvido explicitamente.
- Faltava decidir entre rótulo ativo vs passivo → "Convidado" passivo (sem afordância falsa).

### Suposições
- Presume-se que não há nenhum código JS lendo `sbnav__fname`/avatar para lógica (é estático no contrato) — confirmar por busca rápida antes de editar (provável que não).

### Riscos (prob × impacto)
- **Apagar o copyright por engano (baixa × alto):** mitigado pela decisão explícita de não tocar 1105/1529.
- **Avatar quebrar no modo recolhido (baixa × baixo):** validar `nav-col` (180/217) com o SVG.

### Pontos cegos
- **Acessibilidade:** `aria-label="Avatar"` (1099) deve refletir o novo estado ("Usuário não conectado").
- **Futuro login:** deixar o bloco estruturado para virar botão/conta depois (não obrigatório agora, só não atrapalhar).

## Mudança central desta revisão
Delimita o escopo ao que importa: trocar **só** o bloco do usuário logado (`sbnav__foot`) por um estado neutro passivo ("Convidado" + silhueta), **preservando a linha de direitos autorais** do titular — distinção que o plano antigo não fazia e que evitaria apagar o copyright legítimo.

## Processo
UI → **DS (estado deslogado) → contrato `01` (`sbnav__foot`) → conferência de fidelidade**. Sem backend.

## Arquivos-chave
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `sbnav__foot` (1098-1104, **único bloco a editar**); `sbnav__legal` (1105) e `about-legal` (1529) = **não tocar** (direitos do titular); CSS `sbnav__avatar/finfo/fname/frole` (210-217) e modo `nav-col` (180/217).
- `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04`) — componente "usuário" estado deslogado.
