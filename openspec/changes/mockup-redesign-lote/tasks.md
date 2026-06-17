> **Sincronizado com `docs/GUIA-INTERACOES.md` v1.8.0 (2026-06-17).** Onde houver conflito, a GUIA vale.

## 1. Preparação e shell base

- [x] 1.1 Duplicar/abrir `mockups/painel_final_aprovado.html` como base de trabalho; confirmar tokens do design system (tema claro "Precisão Laranja", IBM Plex, azul=marca, laranja `#E85D04`)
- [x] 1.2 Mapear no shell as telas como blocos alternáveis (espelho do `QStackedWidget`), só uma visível por vez: **Edições em Lote** (alta fidelidade), Editor 2D, Verificador em Lote + stubs "Em breve" (Dashboard, calculadoras, Conversão, Tabelas, Biblioteca ISO)
- [x] 1.3 Estrutura do menu = **gaveta agrupada por seções** (não lista plana): Dashboard · EDIÇÃO · FERRAMENTAS · REFERÊNCIA (GUIA §3)

## 2. Cabeçalho global e menu gaveta

- [x] 2.1 Topo: **apenas a logo FlowNC** (56px, slate #2B3A4A); sem botão "i"; "Abrir/Salvar configuração" não ficam no topo
- [x] 2.2 Menu gaveta: oculta por padrão (some por completo); **botão de toggle no RODAPÉ** da faixa (não no topo), fixo e consistente; conteúdo ocupa a largura toda quando fechada
- [x] 2.3 Gaveta aberta: itens agrupados (ícone + nome) com títulos de seção em cinza — EDIÇÃO: **Edições em Lote** · Editor 2D · Verificador em Lote; FERRAMENTAS (stubs); REFERÊNCIA: Biblioteca de Código ISO. Item ativo com barra laranja. **Códigos e Histórico NÃO estão no menu** (vivem dentro de Edições em Lote)
- [x] 2.4 Abrir/fechar **só por clique no toggle ou Ctrl+B** (nunca por hover); **navegar NÃO fecha** a gaveta (persistente); animação **160ms ease-out** + corte sob `prefers-reduced-motion`; abrir expandida na 1ª visita; lembrar último estado (localStorage)

## 3. Tela Edições em Lote — estrutura

- [x] 3.1 Barra de progresso sutil (~4px) no topo do painel, slate preenchendo em laranja com seta/chevron na ponta; sem números/rótulos; read-only, só nesta tela. **Começa zerada; marcos 33% (1ª alteração) / 66% (programas marcados) / 100% (pronto, seta pulsa)** — sem marco "selecionar pasta" (GUIA §5.1)
- [x] 3.2 Área de trabalho em 2 colunas (esquerda Compositor+Receita maior/foco; direita Programas)
- [x] 3.3 Divisória móvel arrastável com `min-width` (320px) em cada coluna; duplo-clique reseta à proporção padrão; posição "lembrada"

## 4. Compositor (4 abas) + empilhar

- [x] 4.1 Botões Abrir/Salvar **dentro de cada aba** com nome por tipo (Salvar troca / Salvar bloco / Salvar renomeio / Salvar remoção), não no cabeçalho (GUIA §5.2)
- [x] 4.2 Compositor com 4 abas: Substituir código · Inserir bloco · Renomear programa · Remover código
- [x] 4.3 Campos de código aceitam valor digitado fora da biblioteca; autocomplete só sugere; inline "Salvar 'XXX' na biblioteca?"; botão **"Adicionar alterações ao lote"** perto dos campos
- [x] 4.4 **Empilhar com botão "+"** (blocos compactos + movimento de gaveta, ✕ por item) nas abas **Substituir, Inserir bloco e Remover código**; **Renomear NÃO empilha** (1 programa por vez)
- [x] 4.5 Aba Substituir: pares De/Para (Para aceita "✕ Remover"); vira 1 cartão agrupado na Receita
- [x] 4.6 Aba Remover código: só campo "Código"; remoção de palavra de endereço (S→S2000) com aviso do que sai por programa
- [x] 4.7 Aba Renomear: prefixo + começar em Nº + extensão fixa; **exemplo visual ao vivo do prefixo** (PECA_10.nc · PECA_11.nc…) com legenda prefixo/número
- [x] 4.8 **Adicionar ao lote: desmarca os programas marcados SEM rolar a lista** (preserva posição de scroll) + **feedback visual** (toast "Alteração adicionada ao lote" + flash verde→neutro das linhas desmarcadas); o cartão novo pisca na Receita

## 5. Receita de alterações

- [x] 5.1 Cartões read-only `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir` (botão de ação único; Excluir = perigo)
- [x] 5.2 Acordeão dos programas por cartão (nome / data / tamanho / lixeira / divisória 1px)
- [x] 5.3 Alteração órfã: âmbar + ícone ⚠ + texto + 2 botões inline ("Atribuir marcados" / "Remover alteração") que bloqueiam "Executar alteração"
- [x] 5.4 Editar reabre no compositor com banner "Atualizando alteração X" + botão "Atualizar"; cancelar limpa o compositor. Duplicar cria cartão idêntico abaixo. Excluir = sem modal + toast "Desfazer" ~5s

## 6. Painel de Programas (espelho ao vivo)

- [x] 6.1 Abre direto na pasta configurada; lista estilo Explorer: caixinha | Nome | Modificado | Tamanho | botão "Editor 2D"; sem "+ Adicionar" e sem "Aplicar aos marcados"; sem coluna "afetados"
- [x] 6.2 Seleção por caixinha = escopo (barra verde); contador derivado; estado único compartilhado com Verificador em Lote; Marcar/Desmarcar todos (respeita filtro); Espaço marca/desmarca
- [x] 6.3 Espelho ao vivo simulado: arquivo entrando/saindo; item marcado que sai é desmarcado, contador cai, aviso discreto; arquivo novo entra desmarcado
- [x] 6.4 Busca no cabeçalho (filtra, case-insensitive, "contém") + type-ahead (pula sem filtrar) — distintos
- [x] 6.5 Prévia em hover (~400ms): popover com 15 primeiras linhas (só leitura) + "Abrir no Editor 2D"; destaque do painel em foco; botão "Voltar ao topo"
- [x] 6.6 Estados: pasta não configurada (CTA "Escolher pasta") · vazia ("Nenhum programa nesta pasta") · inacessível ("Pasta indisponível — verifique a conexão" + "Tentar de novo", sem apagar seleção)

## 7. Rodapé e janela de revisão

- [x] 7.1 Rodapé com contador (N marcados · N alterações, fonte mono) + botão "Executar alteração" (laranja, único laranja da tela)
- [x] 7.2 Botão desabilitado mostra o **motivo** em texto ao lado (ex.: "falta marcar 1 programa", "alteração 2 sem programas", "nome repetido na alteração 3", "nenhuma alteração criada")
- [x] 7.3 Clicar abre a janela de revisão: resumo (faixa verde nº grande) + avisos só de conflito **real** (por programa, não global) + 1 cartão por alteração (linha original → nova) + linha de segurança SHA-256 sem backup
- [x] 7.4 Barreira consciente: botão de gravar separado e destacado no rodapé fixo, clique deliberado (sem digitar/checkbox). **Após publicar: modal "Executado ✓" + "Ver no Histórico"/"OK — novo lote"; SEM desfazer** (grava sem backup)

## 8. Transversais (toda a UI)

- [x] 8.1 Vocabulário único "alteração" em todos os rótulos; "edição" só na tela Editor 2D
- [x] 8.2 Acessibilidade: sinal não-cromático para seleção (caixinha) e órfã (ícone ⚠ + texto); foco visível; ordem de tabulação gaveta → compositor → programas → rodapé
- [x] 8.3 Responsividade: media query 1280px (barra de progresso fina, densidade compacta, rodapé fixo); validar até 1920px

## 9. Esqueleto das outras telas

- [x] 9.1 Editor 2D: barra única de busca/substituição (campo + contador n/N + setas + "Substituir"/"Substituir todos"), área de aviso reservada, Salvar em barra própria acima do editor; acesso a "Códigos de edição" e "Histórico" (que migraram pra cá)
- [x] 9.2 Verificador em Lote: escopo = programas marcados (herdado), chips de códigos a checar, relatório código × programa
- [x] 9.3 Stubs "Em breve": Dashboard, calculadoras, Conversão de Arquivo, Tabelas (flyout), Biblioteca de Código ISO

## 10. Apresentação parte a parte e GATE

- [ ] 10.1 Conferir o mockup contra a GUIA v1.8.0 e a spec `mockup-redesign-lote`
- [ ] 10.2 Apresentar o painel ao Mestre de cima para baixo, parte a parte (já feito no chat — ajustes incorporados)
- [ ] 10.3 **GATE** — pausar para aprovação do mockup pelo Mestre (nenhum código de app antes disto)

## 11. Pós-GATE (sincronizar — só após aprovação)

- [ ] 11.1 Atualizar `PLAN.md`: FASE 1 concluída + funções novas além de C1–C8 (gaveta agrupada, espelho ao vivo + busca/nav, divisória móvel, empilhar multi-aba)
- [ ] 11.2 Sincronizar `docs/CONTEXTO-FLOWNC.md` e `HANDOFF.md` com o mockup aprovado
- [ ] 11.3 Rodar `openspec validate mockup-redesign-lote --strict` e seguir para `/opsx:apply` da change C1
