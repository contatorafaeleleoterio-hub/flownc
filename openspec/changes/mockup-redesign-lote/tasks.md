## 1. Preparacao e shell base

- [x] 1.1 Duplicar/abrir `mockups/painel_nova_proposta.html` como base de trabalho; confirmar tokens do design system (tema claro "Precisao Laranja", IBM Plex, azul=marca, laranja `#E85D04`)
- [x] 1.2 Mapear no shell as telas como blocos alternaveis (espelho do `QStackedWidget`), so uma visivel por vez: **Edicoes em Lote** (alta fidelidade), Editor 2D, Verificador em Lote + stubs "Em breve" (Dashboard, calculadoras, Conversao, Tabelas, Biblioteca ISO)
- [x] 1.3 Estrutura do menu = **gaveta agrupada por secoes** (nao lista plana): Dashboard · EDICAO · FERRAMENTAS · REFERENCIA (GUIA §3)

## 2. Cabecalho global e menu gaveta

- [x] 2.1 Topo: **apenas a logo FlowNC** (56px, slate #2B3A4A); sem botao "i"; "Abrir/Salvar configuracao" nao ficam no topo
- [x] 2.2 Menu gaveta: oculta por padrao (some por completo); **botao de toggle no RODAPE** da faixa (nao no topo), fixo e consistente; conteudo ocupa a largura toda quando fechada
- [x] 2.3 Gaveta aberta: itens agrupados (icone + nome) com titulos de secao em cinza - EDICAO: **Edicoes em Lote** · Editor 2D · Verificador em Lote; FERRAMENTAS (stubs); REFERENCIA: Biblioteca de Codigo ISO. Item ativo com barra laranja. **Codigos e Historico NAO estao no menu** (vivem dentro de Edicoes em Lote)
- [x] 2.4 Abrir/fechar **so por clique no toggle ou Ctrl+B** (nunca por hover); **navegar NAO fecha** a gaveta (persistente); animacao **160ms ease-out** + corte sob `prefers-reduced-motion`; abrir expandida na 1a visita; lembrar ultimo estado (localStorage)

## 3. Tela Edicoes em Lote - estrutura

- [x] 3.1 Barra de progresso sutil (~4px) no topo do painel, slate preenchendo em laranja com seta/chevron na ponta; sem numeros/rotulos; read-only, so nesta tela. **Comeca zerada; marcos 33% (1a alteracao) / 66% (programas marcados) / 100% (pronto, seta pulsa)** - sem marco "selecionar pasta" (GUIA §5.1)
- [x] 3.2 Area de trabalho em 2 colunas (esquerda Compositor+Receita maior/foco; direita Programas)
- [x] 3.3 Divisoria movel arrastavel com `min-width` (320px) em cada coluna; duplo-clique reseta a proporcao padrao; posicao "lembrada"

## 4. Compositor (4 abas) + empilhar

- [x] 4.1 Botoes Abrir/Salvar **dentro de cada aba** com nome por tipo (Salvar troca / Salvar bloco / Salvar renomeio / Salvar remocao), nao no cabecalho (GUIA §5.2)
- [x] 4.2 Compositor com 4 abas: Substituir codigo · Inserir bloco · Renomear programa · Remover codigo
- [x] 4.3 Campos de codigo aceitam valor digitado fora da biblioteca; autocomplete so sugere; inline "Salvar 'XXX' na biblioteca?"; botao **"Adicionar alteracoes ao lote"** perto dos campos
- [x] 4.4 **Empilhar com botao "+"** (blocos compactos + movimento de gaveta, ✕ por item) nas abas **Substituir, Inserir bloco e Remover codigo**; **Renomear NAO empilha** (1 programa por vez)
- [x] 4.5 Aba Substituir: pares De/Para (Para aceita "✕ Remover"); vira 1 cartao agrupado na Receita
- [x] 4.6 Aba Remover codigo: so campo "Codigo"; remocao de palavra de endereco (S->S2000) com aviso do que sai por programa
- [x] 4.7 Aba Renomear: prefixo + comecar em Nº + extensao fixa; **exemplo visual ao vivo do prefixo** (PECA_10.nc · PECA_11.nc...) com legenda prefixo/numero
- [x] 4.8 **Adicionar ao lote: desmarca os programas marcados SEM rolar a lista** (preserva posicao de scroll) + **feedback visual** (toast "Alteracao adicionada ao lote" + flash verde->neutro das linhas desmarcadas); o cartao novo pisca na Receita

## 5. Receita de alteracoes

- [x] 5.1 Cartoes read-only `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir` (botao de acao unico; Excluir = perigo)
- [x] 5.2 Acordeao dos programas por cartao (nome / data / tamanho / lixeira / divisoria 1px)
- [x] 5.3 Alteracao orfa: ambar + icone ⚠ + texto + 2 botoes inline ("Atribuir marcados" / "Remover alteracao") que bloqueiam "Executar alteracao"
- [x] 5.4 Editar reabre no compositor com banner "Atualizando alteracao X" + botao "Atualizar"; cancelar limpa o compositor. Duplicar cria cartao identico abaixo. Excluir = sem modal + toast "Desfazer" ~5s

## 6. Painel de Programas (espelho ao vivo)

- [x] 6.1 Abre direto na pasta configurada; lista estilo Explorer: caixinha | Nome | Modificado | Tamanho | botao "Editor 2D"; sem "+ Adicionar" e sem "Aplicar aos marcados"; sem coluna "afetados"
- [x] 6.2 Selecao por caixinha = escopo (barra verde); contador derivado; estado unico compartilhado com Verificador em Lote; Marcar/Desmarcar todos (respeita filtro); Espaço marca/desmarca
- [x] 6.3 Espelho ao vivo simulado: arquivo entrando/saindo; item marcado que sai e desmarcado, contador cai, aviso discreto; arquivo novo entra desmarcado
- [x] 6.4 Busca no cabecalho (filtra, case-insensitive, "contém") + type-ahead (pula sem filtrar) - distintos
- [x] 6.5 Previa em hover (~400ms): popover com 15 primeiras linhas (so leitura) + "Abrir no Editor 2D"; destaque do painel em foco; botao "Voltar ao topo"
- [x] 6.6 Estados: pasta nao configurada (CTA "Escolher pasta") · vazia ("Nenhum programa nesta pasta") · inacessivel ("Pasta indisponivel — verifique a conexao" + "Tentar de novo", sem apagar selecao)

## 7. Rodape e janela de revisao

- [x] 7.1 Rodape com contador (N marcados · N alteracoes, fonte mono) + botao "Executar alteracao" (laranja, unico laranja da tela)
- [x] 7.2 Botao desabilitado mostra o **motivo** em texto ao lado (ex.: "falta marcar 1 programa", "alteracao 2 sem programas", "nome repetido na alteracao 3", "nenhuma alteracao criada")
- [x] 7.3 Clicar abre a janela de revisao: resumo (faixa verde nº grande) + avisos so de conflito **real** (por programa, nao global) + 1 cartao por alteracao (linha original -> nova) + linha de seguranca SHA-256 sem backup
- [x] 7.4 Barreira consciente: botao de gravar separado e destacado no rodape fixo, clique deliberado (sem digitar/checkbox). **Apos publicar: modal "Executado ✓" + "Ver no Historico"/"OK — novo lote"; SEM desfazer** (grava sem backup)

## 8. Transversais (toda a UI)

- [x] 8.1 Vocabulario unico "alteracao" em todos os rotulos; "edicao" so na tela Editor 2D
- [x] 8.2 Acessibilidade: sinal nao-cromatico para selecao (caixinha) e orfa (icone ⚠ + texto); foco visivel; ordem de tabulacao gaveta -> compositor -> programas -> rodape
- [x] 8.3 Responsividade: media query 1280px (barra de progresso fina, densidade compacta, rodape fixo); validar ate 1920px

## 9. Esqueleto das outras telas

- [x] 9.1 Editor 2D: barra unica de busca/substituicao (campo + contador n/N + setas + "Substituir"/"Substituir todos"), area de aviso reservada, Salvar em barra propria acima do editor; acesso a "Codigos de edicao" e "Historico" (que migraram pra ca)
- [x] 9.2 Verificador em Lote: escopo = programas marcados (herdado), chips de codigos a checar, relatorio codigo × programa
- [x] 9.3 Stubs "Em breve": Dashboard, calculadoras, Conversao de Arquivo, Tabelas (flyout), Biblioteca de Codigo ISO

## 10. Apresentacao parte a parte e GATE

- [x] 10.1 Conferir o mockup contra a GUIA v1.8.0 e a spec `mockup-redesign-lote`
- [x] 10.2 Apresentar o painel ao Mestre de cima para baixo, parte a parte (ja feito no chat — ajustes incorporados)
- [ ] 10.3 **GATE** — pausar para aprovacao do mockup pelo Mestre (nenhum codigo de app antes disto)

## 11. Pos-GATE (sincronizar — so apos aprovacao)

- [ ] 11.1 Atualizar `PLAN.md`: FASE 1 concluida + funcoes novas alem de C1-C8 (gaveta agrupada, espelho ao vivo + busca/nav, divisoria movel, empilhar multi-aba)
- [ ] 11.2 Sincronizar `docs/CONTEXTO-FLOWNC.md` e `HANDOFF.md` com o mockup aprovado
- [ ] 11.3 Rodar `openspec validate mockup-redesign-lote --strict` e seguir para `/opsx:apply` da change C1
