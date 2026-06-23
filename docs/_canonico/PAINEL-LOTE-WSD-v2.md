# Painel de Edições em Lote — WSD v2.0 (documento canônico descritivo)

> **O que é este documento.** É a descrição canônica, explicativa e *espelho* de como o painel aprovado deve ser. Serve de apoio para construir e manter o mockup. **Regra de manutenção: sempre que o mockup mudar, este documento é atualizado para refletir a mudança — e vice-versa.** Eles devem permanecer idênticos em estrutura, textos, grupos de itens e interações.
>
> **Status:** direção aprovada pelo Mestre em sessão de refino (23/06/2026), pergunta a pergunta, zona por zona. Fonte da proposta: `FlowNC_claude_Lote_v2.md` (WSD v2.0). Documento operacional de construção: `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md` (aponta para cá).
>
> **Contrato visual:** todo token de cor, tipografia, componente e estado vem do **design system** — `docs/_canonico/design-system.html` (HTML = fonte da verdade) + `docs/_canonico/DESIGN-SYSTEM.md`. Não há painel/protótipo anterior a herdar: o desenho é do zero.

---

## 1. Princípio central (a lógica da proposta)

O foco do painel é **o programa, não a alteração**. Esta é a virada de modelo da v2: nas versões anteriores as edições viviam numa lista própria, separada dos arquivos; agora cada edição é **anexada ao próprio programa** e aparece como **chip na linha dele**.

Modelo mental do usuário: *"olho para o programa e vejo imediatamente tudo o que vai acontecer com ele."*

Consequência lógica que rege todo o resto:
- As edições são **planejadas (pending)** — montadas no topo e penduradas nos programas marcados. Elas **não tocam o arquivo** até o usuário clicar **Executar**.
- A área de trabalho é a **verdade única** do estado: cada linha mostra seus chips, conflitos e o atalho de edição manual.
- Não existe "lista de alterações" em lugar nenhum — a lista *é* a coluna de chips dentro de cada programa.

---

## 2. Layout de zonas

```
┌──────┬──────────────────────────────────────────┐
│      │  EDITOR DE LOTE (topo central)           │
│      │  [Substituir][Inserir][Renomear][Remover]│
│ MENU │  campos da aba ativa ………………… [+ Adicionar│      ┌─────────┐
│ LAT. │                       edição aos arquivos]│      │ EDITOR  │
│ (DS) ├──────────────────────────────────────────┤      │ DIREITO │
│      │  ÁREA DE TRABALHO (centro-inferior)      │      │ desliza │
│      │  [+ Importar]            ☑ selecionar tudo│      │ G-code  │
│      │  ☐ Programa A  [Substituir]        ✎      │      │ estado  │
│      │  ☐ Programa B  [Substituir][Renomear] ✎   │      │ atual   │
│      │  ☐ Programa C  [Inserir] ⚠            ✎   │      └─────────┘
│      │  ☐ Programa D  (sem edições)        ✎     │
├──────┴──────────────────────────────────────────┤
│  BARRA DE RESUMO (rodapé fixo)                   │
│  N programas · N alterações · N avisos [Executar]│
└──────────────────────────────────────────────────┘
```

| Zona | Posição | Papel |
|------|---------|-------|
| Menu lateral | Esquerda | Navegação (design system). Retrátil; estado recolhido lembrado. |
| Editor de Lote | Topo central | Monta a edição (4 abas) e a anexa aos marcados. |
| Área de Trabalho | Centro-inferior | Fila de programas; cada linha = checkbox + nome + chips + atalho editar. |
| Painel direito | Direita (recolhido) | Editor individual do G-code; desliza ao "Editar". |
| Barra de resumo | Rodapé (largura total) | Contagens reais + botão Executar. |

---

## 3. Decisões aprovadas (com a lógica de cada uma)

1. **Chips de edição (não "badges" S/I/R/X).** Chip com **ícone + palavra da ação** — *Substituir · Inserir · Renomear · Remover* — coloridos e consistentes. *Por quê:* o público (operadores, não-técnicos) lê uma palavra mais rápido que uma letra críptica. Linha com muitas edições **colapsa para ícone + contador** (ex: `⚙ 3`) que expande ao clicar, para não poluir.
2. **Chip é clicável, com revelação progressiva.** Clicar abre a linha de detalhe expansível **inline na própria linha** (usando a classe `.exprow-expand` padronizada no Design System): exibe o de→para ou o detalhe de cada alteração em formato de chip removível (`.rmchip` estilizado com a cor da ação correspondente) + um **✕ (`.rx` de exclusão)** para desfazer apenas aquela alteração específica. *Por quê:* mantém o operador focado na área de trabalho; conferindo e desfazendo ações com rapidez e sem abrir modais ou trocar de tela.
3. **Alvo da edição = seleção por checkbox.** "Adicionar edição aos arquivos" só age nos programas **marcados**; **desabilitado** (com dica) quando nada marcado. Há checkbox-mestre "selecionar tudo". *Por quê:* controle explícito e previsível; evita aplicar em arquivo errado.
4. **Origem = fila importada manual.** Entram via **seletor nativo do Windows** ([+ Importar]); fila **estática**, só muda por importar/remover. *Por quê:* simplicidade e previsibilidade; sem espelho ao vivo de pasta.
5. **Edições são planejadas até Executar.** Os chips são o *plano*; nada é gravado antes. *Por quê:* coerência com gravação segura e com o painel direito mostrar o estado real.
6. **Painel direito = editor individual do G-code.** Ícone **lápis "Editar"** na linha → painel desliza da direita mostrando o **código no estado atual real** (antes de Executar = original; depois = atualizado), permitindo **ajuste pontual manual**. Fecha **sem perder contexto**; overlay com leve escurecimento. *Por quê:* a v2 reserva a direita exclusivamente ao programa individual; o lote vive no topo.
7. **Editor de Lote = abas fixas (segmented control).** As 4 abas sempre visíveis; só a área de campos abaixo troca. Padrão **Substituir**. Botão "Adicionar edição aos arquivos" fixo. Campos por aba: Substituir (de→para) · Inserir (bloco + posição) · Renomear (padrão prefixo+nº) · Remover (código-alvo). *Por quê:* padrão limpo, previsível, sem empilhar altura.
8. **Executar = Confirma → grava → relatório.** Diálogo de confirmação (N programas · N alterações · N avisos), gravação ao confirmar (**sobrescreve o original**, como o app já faz), e **relatório final por programa** (sucesso/erro). Os chips passam a "aplicado". *Por quê:* segurança antes de uma ação irreversível; feedback claro depois.
9. **Verificação = tela/aba própria.** Capacidade dedicada no menu (relatório **código × programa** antes de publicar), **não** embutida no Executar. *Por quê:* alinha com a decisão de produto canônica (§13 do CONTEXTO) de verificação como gate dedicado.
10. **Menu lateral = o do design system.** Itens e comportamento de recolhimento **já definidos** no DS (gaveta retrátil `sbnav__*`). Funções futuras aparecem **desabilitadas / "em breve"**. (Desconsiderar a menção a "círculo preto" da proposta original.)
11. **Animações sutis e rápidas (industrial).** ~150–200ms, ease-out. Painel direito desliza suave; chips surgem com leve fade; abas trocam sem salto; detalhe inline expande/colapsa suave. *Por quê:* sensação de ferramenta profissional ágil, sem distração.
12. **Conflito/pendência = ícone âmbar + detalhe ao clicar.** O chip da edição que não se aplica (ex.: `G54` ausente, colisão de renomear) ganha **tom âmbar + ícone de alerta**; clicar abre o detalhe explicando ("G54 não encontrado neste programa"). A **linha permanece calma** — destaque forte só para erro que **bloqueia** a publicação. O contador de **avisos** na barra de resumo soma. *Por quê:* clareza sem poluir a área.
13. **Arquivo final do mockup aprovado.** O HTML final desta tela deve ser criado como **`mockups/FlowNC_painel_final_aprovado.html`**. Este é o nome-alvo do contrato visual da tela de Lote; qualquer mockup temporário ou anterior não deve ser usado como base.
14. **Tema padrão = claro operacional.** O mockup abre em **tema claro**, usando o `design-system.html` como fonte de verdade: azul/slate para estrutura, laranja apenas para ação, foco em anel azul e semânticos do DS para sucesso/atenção/erro/info. O tema escuro pode existir só como referência futura, mas não é o padrão desta entrega.
15. **Estados obrigatórios do mockup.** O HTML deve demonstrar, no mínimo: estado vazio sem programas; fila importada com exemplos `O2500`, `O2501`, `O2502`, `O2503`; nada selecionado com botão de adicionar desabilitado; seleção ativa; chip planejado; chip expandido inline; conflito âmbar; erro bloqueante; confirmação de Executar; relatório final. *Por quê:* o mockup precisa validar fluxo e estados, não só uma tela bonita.
16. **Contagens e avisos seguem simulação honesta.** A barra de resumo mostra contagens derivadas do plano visível: programas importados, programas selecionados, edições planejadas e avisos detectados visualmente pela simulação do mockup. Não usar número decorativo sem relação com a fila exibida. *Por quê:* mantém o princípio de números honestos mesmo no protótipo.
17. **Editor rápido e Editor completo são lugares diferentes.** O painel direito da tela de Lote é o **Editar rápido**: compacto, contextual e suficiente para ajuste pontual, com visualização do G-code, busca de código, substituir item/ocorrência e salvar. Ambos os visualizadores de G-code implementam **realce de sintaxe (Syntax Highlighting) por cor de família de código** (G-codes em azul `var(--info)`, M-codes em laranja `var(--accent)`, coordenadas X/Y/Z em verde `var(--ok)`, parâmetros F/S/T em dourado `var(--warn)` e comentários em cinza `var(--tx-3)` em itálico). A tela **Editor** do menu continua sendo o editor completo: área maior, mais ferramentas, busca/substituição completa e fluxo mais confortável para trabalho prolongado. *Por quê:* o Lote não vira uma tela pesada, mas também não deixa o operador sem ajuste rápido e melhora drasticamente a legibilidade da sintaxe CNC.
18. **Salvar no Editar rápido grava imediatamente.** Ao editar pelo painel direito e clicar **Salvar**, o arquivo é salvo imediatamente, com feedback claro. Essa gravação manual é separada dos chips planejados do lote, que continuam pendentes até **Executar**. *Por quê:* edição manual é uma ação direta; edição em lote é plano pendente.
19. **Após Executar, o plano vira resultado.** Executar abre confirmação, grava, mostra relatório por programa e muda chips para estado **Aplicado**. Depois disso, os chips aplicados permanecem como registro visual; para nova rodada, o usuário altera/limpa o plano ou importa nova fila. *Por quê:* evita executar de novo sem perceber e preserva rastreabilidade imediata.
20. **Renomear exige prévia visual.** A aba Renomear mostra o nome atual e o novo nome gerado antes de anexar/executar, preservando extensão, com prefixo + número auto-incremental e validação tudo-ou-nada para nome inválido, repetido ou colisão. *Por quê:* renomear arquivo é sensível e precisa de confiança antes de gravar.
21. **Remover aceita token exato e endereço com valor variável.** A aba Remover permite informar um código exato (`M09`, `G28`) ou só a letra/endereço (`S`, `F`, etc.). Quando o usuário informa só o endereço, o app remove a palavra completa com seu valor variável (`S2000`, `S1500`, `F2.5`, `S-100`). A prévia/aviso deve mostrar por programa o que será retirado. *Por quê:* cobre o caso real do chão de fábrica sem obrigar o operador a procurar cada valor.
22. **Linha de programa segue padrão Explorer do DS.** A área de trabalho deve usar linha/tabela densa e legível com checkbox, nome em mono, pasta/caminho curto quando útil, modificado, tamanho, chips e ação de editar. O layout deve funcionar para lote pequeno e grande, com rolagem vertical e largura estável. *Por quê:* melhora comparação, confiança e velocidade.
23. **Colapso de chips por legibilidade.** Até 2 chips, mostrar todos. A partir de 3, mostrar o primeiro chip e um controle `+N`/contador que expande os demais inline. O colapso deve preservar alerta âmbar visível quando houver pendência. *Por quê:* reduz poluição sem esconder risco.
24. **Verificação herda a fila atual.** A tela Verificação é própria no menu, mas pode receber a fila/programas marcados da tela de Lote por uma ação de ponte, como **Abrir no Verificador**. Se não houver fila, mostra estado vazio com importar arquivos. *Por quê:* a verificação é dedicada, mas não quebra o fluxo operacional.

---

## 4. Guia de interações (fluxo completo)

1. **Importar** — `[+ Importar]` → seletor nativo do Windows → arquivos entram na fila (estática).
2. **Selecionar** — marca um ou mais programas (checkbox por linha ou "selecionar tudo").
3. **Montar a edição** — no Editor de Lote (topo): escolhe a aba (ex.: Substituir → `G54 → G55`), preenche os campos.
4. **Anexar** — clica **"Adicionar edição aos arquivos"** (só habilitado com seleção) → a edição vira **chip** nas linhas marcadas.
5. **Conferir/ajustar** — clica num chip → detalhe inline (de→para + ✕). Conflito → chip âmbar com explicação. Para ajuste fino no código: clica no **lápis** → painel direito desliza com o G-code (estado atual) → edita → Salvar/Fechar volta sem perder contexto.
6. **Resumo ao vivo** — a barra do rodapé mostra contagens coerentes com a simulação visível (programas, selecionados, alterações e avisos).
7. **Executar** — botão no rodapé → diálogo de confirmação → grava (sobrescreve original) → **relatório por programa**; chips viram "aplicado". O painel direito, reaberto, mostra o código já atualizado.
8. **Verificar** (opcional, antes/depois) — tela própria no menu: varre os programas marcados e gera relatório **código × programa**.

### Microinterações e estados
- **Botão "Adicionar edição"**: habilitado só com ≥1 programa marcado; tooltip de dica quando desabilitado.
- **Chip**: hover sutil; clique alterna detalhe inline; ✕ remove a edição planejada daquele programa e atualiza o contador.
- **Linha de programa**: estado vazio = "(sem edições)"; estado com aviso = ícone âmbar ao lado dos chips; estado bloqueante = tratamento de erro do DS.
- **Painel direito**: animação de slide-in da direita; fundo escurece levemente; fecha por botão ou clique fora (sem perder edições montadas).
- **Renomear em lote**: **tudo-ou-nada** — valida o lote inteiro (nome inválido / repetido / colisão) **antes** de mover qualquer arquivo (regra de produto canônica).
- **Remover com valor variável**: informar só o endereço (`S`) remove a palavra inteira encontrada por programa (`S2000`, `S1500` etc.) e mostra prévia do que será retirado.
- **Editar rápido**: salvar no painel direito grava imediatamente e exibe feedback; não transforma a alteração manual em chip pendente.

---

## 5. Design system a usar (referência obrigatória)

- **Fonte da verdade visual:** `docs/_canonico/design-system.html` + `docs/_canonico/DESIGN-SYSTEM.md` + `docs/_canonico/MAPA-ELEMENTOS.md`.
- **Paleta:** **azul = estrutura/marca**, **laranja `#E85D04` (claro) / `#F26511` (escuro) = ação**, texto sobre laranja escuro `--on-accent #21130A`. Foco = anel azul. Semânticos: verde (ok), **dourado/âmbar = atenção** (usado nos conflitos), vermelho (erro), azul (info).
- **Tipografia:** **IBM Plex Sans** (interface) + **IBM Plex Mono** (códigos, nomes de programa, números), embutidas/offline.
- **Componentes:** botões, campos, abas (segmented), checkboxes, modais/diálogos, toasts, estados vazios, dropdowns, menu lateral (`sbnav__*`) — **todos saem do DS**; não recriar nem prescrever cores/medidas aqui.
- **Logomarca:** ativo oficial fiel em `flownc/assets/brand/` — **nunca recriar/redesenhar**; copiar o arquivo/`data:` ao exibir.

> Observação de sincronia: o app (`flownc/theme.py`) ainda usa a paleta antiga — portar só **depois** que o DS fechar. O mockup segue o DS.

---

## 6. Manutenção (espelho mockup ↔ doc)

- Este documento e o mockup são **espelhos**. Qualquer alteração num exige atualizar o outro **na mesma sessão**.
- Mudou texto, posição, grupo de itens, interação ou animação no mockup → **edite as seções 1–5 aqui** para refletir.
- Ao final de cada sessão que toque o painel, confira: as 12 decisões (§3) e o guia de interações (§4) continuam batendo com o mockup?
- O documento operacional de construção (`docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`) é derivado e aponta para cá; o `PLAN.md` e as changes OpenSpec consomem estas decisões.

## 7. Critérios do mockup final

- Arquivo final: **`mockups/FlowNC_painel_final_aprovado.html`**.
- Tema padrão: **claro operacional**, seguindo apenas tokens/componentes do `design-system.html`.
- Dados de exemplo obrigatórios: programas `O2500`, `O2501`, `O2502`, `O2503`.
- Estados obrigatórios: vazio, importado, sem seleção, com seleção, chip planejado, chip expandido, conflito âmbar, erro bloqueante, confirmação, relatório final.
- Editor rápido obrigatório no painel direito: G-code, buscar código, substituir ocorrência/item, salvar imediato e fechar sem perder contexto.
- Editor completo permanece separado na tela Editor do menu, com visualização maior e ferramentas completas.
- Renomear deve mostrar prévia de nomes antes de executar.
- Remover deve demonstrar código exato e endereço com valor variável.
- Linha de programa deve seguir o padrão Explorer/tabela densa do DS.
- Menu lateral deve usar a gaveta `sbnav__*` do design system, com funções futuras desabilitadas / "em breve".

*FlowNC · Painel de Edições em Lote · WSD v2.0 · canônico descritivo · 23/06/2026*
