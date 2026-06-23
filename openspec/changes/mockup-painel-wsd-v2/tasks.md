## 1. Preparação e shell base

- [ ] 1.1 Criar `mockups/FlowNC_painel_final_aprovado.html` do zero, importando só tokens/componentes do `docs/_canonico/design-system.html` (tema claro operacional; azul=marca, laranja `#E85D04`=ação; IBM Plex Sans/Mono offline). Não reusar CSS de mockups descartados
- [ ] 1.2 Montar o grid das 5 zonas (menu · editor de lote topo · área de trabalho · painel direito recolhido · barra de resumo rodapé) conforme canônico §2
- [ ] 1.3 Menu lateral = gaveta `sbnav__*` do DS, retrátil com estado lembrado; itens de navegação + funções futuras "em breve"/desabilitadas

## 2. Editor de Lote (topo)

- [ ] 2.1 Segmented control com 4 abas fixas (Substituir/Inserir/Renomear/Remover), padrão Substituir; só a área de campos troca, sem mudar altura
- [ ] 2.2 Campos por aba: Substituir (de→para) · Inserir (bloco + posição) · Renomear (prefixo + nº, com prévia do nome novo) · Remover (código exato ou só endereço, ex.: `S`→`S2000`)
- [ ] 2.3 Botão "Adicionar edição aos arquivos" fixo; desabilitado com tooltip quando nada marcado; habilitado com ≥1 marcado

## 3. Área de Trabalho (fila de programas)

- [ ] 3.1 `[+ Importar]` simula seletor nativo; fila estática com exemplos `O2500`–`O2503`; estado vazio com CTA importar
- [ ] 3.2 Linha padrão Explorer do DS: checkbox | nome mono | modificado | tamanho | chips | lápis editar; checkbox-mestre "selecionar tudo"; contador de selecionados
- [ ] 3.3 Anexar edição vira chip na(s) linha(s) marcada(s); barra de resumo atualiza contagens

## 4. Chips e revelação progressiva

- [ ] 4.1 Chip = ícone + palavra (Substituir/Inserir/Renomear/Remover), cor por ação; estado planejado até Executar
- [ ] 4.2 Clique no chip expande detalhe inline (`.exprow-expand`) com `.rmchip` colorido + `.rx` para desfazer aquela alteração
- [ ] 4.3 Colapso `+N` a partir de 3 chips, preservando alerta âmbar visível
- [ ] 4.4 Conflito = chip âmbar + ícone de alerta; clique explica o motivo; soma no contador de avisos

## 5. Painel direito (Editar rápido G-code)

- [ ] 5.1 Lápis abre painel que desliza da direita (~150–200ms, overlay leve); fecha por botão/clique fora sem perder edições montadas
- [ ] 5.2 Realce de sintaxe por família: G `--info`, M `--accent`, X/Y/Z `--ok`, F/S/T `--warn`, comentário `--tx-3` itálico
- [ ] 5.3 Buscar código + substituir ocorrência/item; botão Salvar grava imediato com feedback (separado dos chips planejados)

## 6. Barra de resumo e Executar

- [ ] 6.1 Rodapé com contagens honestas derivadas da fila visível (programas · alterações · avisos) + botão Executar
- [ ] 6.2 Executar abre confirmação (N programas · N alterações · N avisos)
- [ ] 6.3 Confirmar → relatório por programa (sucesso/erro); chips passam a "aplicado"
- [ ] 6.4 Erro bloqueante (ex.: colisão de renomear) usa tratamento de erro do DS e bloqueia Executar

## 7. Verificação e demais telas (esqueleto)

- [ ] 7.1 Tela Verificação própria no menu: esqueleto do relatório código × programa; ação-ponte "Abrir no Verificador"; estado vazio com importar
- [ ] 7.2 Stubs mínimos das demais telas (Editor completo, Códigos, Histórico) só para travar menu/navegação

## 8. Estados, animações e revisão

- [ ] 8.1 Demonstrar os 10 estados obrigatórios (vazio · importado · sem seleção · com seleção · chip planejado · chip expandido · conflito âmbar · erro bloqueante · confirmação · relatório final)
- [ ] 8.2 Animações sutis ~150–200ms ease-out (slide do painel, fade de chips, troca de aba, expand/colapso) + corte sob `prefers-reduced-motion`
- [ ] 8.3 Conferir o mockup contra as 24 decisões (§3) e o guia de interações (§4) do canônico `PAINEL-LOTE-WSD-v2.md`; sincronizar doc espelho se algo divergir

## 9. Apresentação e GATE

- [ ] 9.1 Apresentar o painel ao Mestre de cima para baixo, parte a parte (regra "pausar a cada finalização")
- [ ] 9.2 **GATE** — pausar para aprovação do mockup pelo Mestre (nenhum código de app antes disto)

## 10. Pós-GATE (sincronizar — só após aprovação)

- [ ] 10.1 Marcar `mockup-redesign-lote` como obsoleta (arquivar via `/opsx:archive` ou mover para `_descarte/`)
- [ ] 10.2 Atualizar `PLAN.md` e `HANDOFF.md` com o mockup aprovado; sincronizar `docs/_canonico/PAINEL-LOTE-WSD-v2.md` ↔ HTML
- [ ] 10.3 Rodar `openspec validate mockup-painel-wsd-v2 --strict` e seguir para a FASE 2
