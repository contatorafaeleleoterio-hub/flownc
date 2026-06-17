## 1. Preparação e shell base

- [ ] 1.1 Duplicar/abrir `mockups/painel_final_aprovado.html` como base de trabalho; confirmar tokens do design system (tema claro "Precisão Laranja", IBM Plex, azul=marca, laranja `#E85D04`)
- [ ] 1.2 Mapear no shell as 5 seções de tela (Lote, Editor, Códigos, Histórico, Verificar) como blocos alternáveis (espelho do `QStackedWidget`), só uma visível por vez
- [ ] 1.3 Corrigir o princípio "4 lugares fixos" → 5 telas no comentário/estrutura do shell

## 2. Cabeçalho global e menu gaveta

- [ ] 2.1 Topo: deixar **apenas a logo FlowNC**; remover o botão "i" e garantir que "Abrir/Salvar configuração" não fiquem no topo
- [ ] 2.2 Menu gaveta: oculta por padrão (some por completo), seta no topo abre/fecha, seta inverte quando aberta; conteúdo ocupa a largura toda quando fechada
- [ ] 2.3 Gaveta aberta: 5 itens (ícone + nome) Lote · Editor · Códigos · Histórico · Verificar, item ativo com barra laranja; clicar navega
- [ ] 2.4 Atalho **Ctrl+B** alterna a gaveta; abrir expandida na 1ª visita; lembrar último estado (localStorage)

## 3. Tela Lote — estrutura

- [ ] 3.1 Barra de progresso sutil (~4 px) no topo do painel, slate preenchendo em laranja da esquerda p/ direita com seta/chevron discreta na ponta; sem números nem rótulos; read-only, só na tela Lote (substitui o stepper 1-2-3 — GUIA §5.1)
- [ ] 3.2 Área de trabalho em 2 colunas (esquerda Compositor+Receita maior/foco; direita Programas)
- [ ] 3.3 Divisória móvel arrastável entre as colunas com `min-width` em cada uma; duplo-clique reseta à proporção padrão; posição "lembrada"

## 4. Tela Lote — compositor (4 abas)

- [ ] 4.1 Botões "Abrir/Salvar configuração" **dentro de cada aba** do compositor (nome por tipo: "Salvar bloco", "Salvar troca"…), não no cabeçalho da seção (GUIA §5.2)
- [ ] 4.2 Compositor com 4 abas: Substituir código · Inserir bloco · Renomear programa · **Remover código**
- [ ] 4.3 Aba "Remover código": campos iguais ao Substituir com destino vazio (remove só o código, preserva a linha)
- [ ] 4.4 Campos de código aceitam valor digitado fora da biblioteca; autocomplete só sugere; botão **"Adicionar alteração"**

## 5. Tela Lote — receita de alterações

- [ ] 5.1 Cartões read-only `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir` (botão de ação único; Excluir = perigo)
- [ ] 5.2 Acordeão dos programas por cartão (nome / data / tamanho / lixeira / divisória 1px)
- [ ] 5.3 Estado de **alteração órfã**: âmbar + ícone ⚠ + 2 botões inline ("Atribuir marcados" / "Remover alteração") que bloqueiam o "Executar alteração"
- [ ] 5.4 Editar reabre no compositor com banner + botão "Atualizar" (sem edição inline no cartão)

## 6. Tela Lote — painel de Programas (espelho ao vivo)

- [ ] 6.1 Abre direto na pasta configurada; lista estilo Explorer: caixinha | Nome | Modificado | Tamanho; sem "+ Adicionar" e sem "Aplicar aos marcados"; sem coluna "afetados"
- [ ] 6.2 Seleção por caixinha = escopo (barra verde); contador derivado; estado único compartilhado com a tela Verificar
- [ ] 6.3 Espelho ao vivo simulado: gatilho de demonstração de arquivo entrando/saindo; item marcado que sai é desmarcado, contador cai, aviso discreto; arquivo novo entra desmarcado
- [ ] 6.4 Busca no cabeçalho (filtra) + navegação por digitação type-ahead (pula sem filtrar) — recursos distintos
- [ ] 6.5 Destaque do painel em foco, atalhos de acesso rápido e botão "Voltar ao topo"
- [ ] 6.6 Estados do painel: pasta não configurada (CTA "Escolher pasta") · vazia ("Nenhum programa nesta pasta") · inacessível ("Pasta indisponível — verifique a conexão" + "Tentar de novo", sem apagar a seleção)

## 7. Tela Lote — rodapé e janela de revisão

- [ ] 7.1 Rodapé com contador de escopo (N marcados · N alterações, fonte mono) + botão "Executar alteração" (laranja, único laranja da tela)
- [ ] 7.2 Botão desabilitado mostra o **motivo** em texto visível ao lado (ex.: "falta marcar 1 programa", "alteração 2 sem programas", "nome repetido na alteração 3")
- [ ] 7.3 Clicar abre a janela de revisão com a contagem real (código × programa)
- [ ] 7.4 Barreira consciente: botão de gravar separado e destacado, exige clique deliberado; após gravar, aviso com desfazer

## 8. Transversais (toda a UI)

- [ ] 8.1 Vocabulário único "alteração" em todos os rótulos; "edição" só na tela Editor
- [ ] 8.2 Acessibilidade: sinal não-cromático para seleção (caixinha) e órfã (ícone ⚠ + texto); foco visível; ordem de tabulação gaveta → compositor → programas → rodapé
- [ ] 8.3 Responsividade: media query 1280 px (barra de progresso continua fina, densidade compacta, rodapé fixo); validar até 1920 px

## 9. Esqueleto das outras 4 telas

- [ ] 9.1 Editor: barra única de busca/substituição (campo + contador n/N + setas + "Substituir"/"Substituir todos"), área de aviso reservada, Salvar em barra própria
- [ ] 9.2 Códigos: 2 seções (simples × blocos), "Editar" por linha, input editável com autocomplete
- [ ] 9.3 Histórico: lista de execuções (esqueleto)
- [ ] 9.4 Verificar: escopo = programas marcados (herdado), chips de códigos a checar, relatório código × programa

## 10. Apresentação parte a parte e GATE

- [ ] 10.1 Conferir o mockup contra a spec `mockup-redesign-lote` (todos os requisitos) e contra a seção 11 da proposta
- [ ] 10.2 Apresentar o painel ao Mestre **de cima para baixo**, parte a parte, ajustando conforme o retorno
- [ ] 10.3 **GATE** — pausar para aprovação do mockup pelo Mestre (nenhum código antes disto)

## 11. Pós-GATE (sincronizar — só após aprovação)

- [ ] 11.1 Atualizar `PLAN.md`: marcar a FASE 1 do redesign concluída e acrescentar as funções novas além de C1–C8 (gaveta retrátil, espelho ao vivo + busca/nav, divisória móvel)
- [ ] 11.2 Sincronizar `docs/CONTEXTO-FLOWNC.md` e `HANDOFF.md` com o mockup aprovado
- [ ] 11.3 Rodar `openspec validate mockup-redesign-lote --strict` e seguir para `/opsx:apply` da change C1
